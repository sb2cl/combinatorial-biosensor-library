from pathlib import Path
import sbol3
doc=sbol3.Document()
doc.read(str(Path(__file__).resolve().parents[1]/'sbol/biosensor_library.candidate.sbol3.xml'))
report=doc.validate()
for issue in report.errors: print('ERROR:',issue)
for issue in report.warnings: print('WARNING:',issue)
raise SystemExit(1 if report.errors else 0)
