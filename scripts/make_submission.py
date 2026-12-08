"""Regenerate the NCBI upload files from the curated local records."""
from pathlib import Path
import csv
from Bio import SeqIO
ROOT = Path(__file__).resolve().parents[1]

def records():
    return [SeqIO.read(f, 'genbank') for f in sorted((ROOT/'genbank').glob('*.gb'))]

def feature_lines(record):
    yield '>Feature '+record.name
    for feature in record.features:
        if feature.type == 'source':
            continue
        for i, part in enumerate(feature.location.parts):
            start, end = int(part.start)+1, int(part.end)
            if part.strand == -1:
                start, end = end, start
            yield '\t'.join([str(start), str(end)]+([feature.type] if i==0 else []))
        for key, values in feature.qualifiers.items():
            if key == 'translation':
                continue
            for value in values:
                yield '\t\t\t'+key+'\t'+' '.join(value.split())

def main():
    out = ROOT/'submission'; out.mkdir(exist_ok=True)
    recs=records()
    with (out/'biosensor_library.fsa').open('w',encoding='ascii',newline='\n') as f:
        for r in recs:
            f.write('>'+r.name+'\n')
            seq=str(r.seq).upper()
            for i in range(0,len(seq),70): f.write(seq[i:i+70]+'\n')
    with (out/'genbank_source_modifiers.txt').open('w',encoding='ascii',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n'); w.writerow(['Sequence_ID','Organism','Clone','Lab_host'])
        for r in recs:
            q=r.features[0].qualifiers
            w.writerow([r.name,'expression vector '+r.name,q['clone'][0],q['lab_host'][0]])
    with (out/'genbank_feature_table.tbl').open('w',encoding='ascii',newline='\n') as f:
        for r in recs:
            f.write('\n'.join(feature_lines(r))+'\n')
if __name__=='__main__': main()
