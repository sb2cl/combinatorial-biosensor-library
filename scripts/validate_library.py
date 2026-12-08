"""Local consistency checks; not a substitute for NCBI or SBOL validators."""
from pathlib import Path
import csv, hashlib
from Bio import SeqIO
from rdflib import Graph, Namespace, URIRef, RDF
from make_submission import records, feature_lines, ROOT

def main():
    recs=records(); ids=[r.name for r in recs]; assert len(ids)==len(set(ids))==14
    sub=ROOT/'submission'; fasta={r.id:str(r.seq).upper() for r in SeqIO.parse(sub/'biosensor_library.fsa','fasta')}
    with (ROOT/'metadata/constructs.csv').open() as f: metadata={x['plasmid']:x for x in csv.DictReader(f)}
    with (sub/'genbank_source_modifiers.txt').open() as f: source={x['Sequence_ID']:x for x in csv.DictReader(f,delimiter='\t')}
    assert set(ids)==set(fasta)==set(metadata)==set(source)
    g=Graph().parse(ROOT/'sbol/biosensor_library.candidate.sbol3.xml'); s=Namespace('http://sbols.org/v3#'); base='https://github.com/sb2cl/combinatorial-biosensor-library/'
    cds=0; features=0
    for r in recs:
        seq=str(r.seq).upper(); assert set(seq)<=set('ACGT'); assert r.annotations['topology']=='circular'
        assert seq==fasta[r.name]; assert hashlib.sha256(seq.encode()).hexdigest()==metadata[r.name]['sequence_sha256']
        assert source[r.name]['Lab_host']==r.features[0].qualifiers['lab_host'][0]=='Escherichia coli 10G'
        component=URIRef(base+r.name); sequence=g.value(component,s.hasSequence); assert str(g.value(sequence,s.elements)).upper()==seq
        for f in r.features:
            assert all(0<=int(x.start)<int(x.end)<=len(seq) for x in f.location.parts)
            if f.type=='source': continue
            features+=1
            if f.type=='CDS':
                aa=str(f.extract(r.seq).translate(table=int(f.qualifiers['transl_table'][0]),cds=True)); assert aa==f.qualifiers['translation'][0]; cds+=1
    table=(sub/'genbank_feature_table.tbl').read_text(encoding='ascii'); assert table=='\n'.join(line for r in recs for line in feature_lines(r))+'\n'
    assert len(list(g.subjects(RDF.type,s.CombinatorialDerivation)))==3
    assert len(list(g.subjects(RDF.type,s.VariableFeature)))==4
    print(f'PASS local checks: {len(ids)} plasmids; {sum(len(r.seq) for r in recs)} nt; {cds} CDS; {features} features; {len(g)} SBOL RDF triples.')
    print('Formal NCBI/pySBOL3 validation is separate.')
if __name__=='__main__': main()
