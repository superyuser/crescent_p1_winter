"""Verify the integrated board and recreate the baseline only in a temporary directory."""
import csv,difflib,hashlib,json,sys,shutil,tempfile,subprocess,os
from pathlib import Path
from contextlib import redirect_stdout
code=Path(__file__).resolve().parent
root=code.parent
out=root/'Checks'
out.mkdir(exist_ok=True)
proj=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root.parents[1]
file='Crescent_P1_A6.kicad_pcb'
old='71c0b485ea0efbb8d0b86f657694578a21dd55f3eb0d852618dfa1d800bae528'
new='d00b9b3930fe939b5d746027247f8c4a085faa46a93a22e793ff081f0e18fe99'
def sha(b):return hashlib.sha256(b).hexdigest()
def run(*cmd):
    return subprocess.run(list(map(str,cmd)),check=True,stdout=subprocess.PIPE,text=True).stdout
def clean(p):
    return [line for line in p.read_text().splitlines() if not any(t in line for t in ['CreationDate','Created by KiCad','; DRILL file KiCad'])]
def check():
    before=Path('Board')
    after=Path('Trial')
    pcb=(proj/file).read_bytes()
    assert sha(pcb)==new,'Expects the original 10B delivery'
    prev=pcb
    for src,dst in [(b'112.75 103.86',b'112.9 103.9'),(b'112.85 104.06',b'113 104.1')]:
        for k in [b'start',b'end']:
            prev=prev.replace(b'('+k+b' '+src+b')',b'('+k+b' '+dst+b')')
    assert sha(prev)==old
    (out/'Board.diff').write_text(''.join(difflib.unified_diff(prev.decode().splitlines(True),pcb.decode().splitlines(True),'Step08_B_fill','Step10B')))
    print('KiCad CLI',run('kicad-cli','version').strip())
    print('B_fill',sha(prev),'\n10B',sha(pcb))
    for folder,rev,raw in [(before,'Baseline',prev),(after,'Integrated',pcb)]:
        folder.mkdir()
        for p in proj.iterdir():
            if p.suffix in ('.kicad_sch','.kicad_dru','.kicad_pro','.kicad_sym','.pretty') or p.name.endswith('-lib-table'):
                if p.is_file():shutil.copyfile(p,folder/p.name)
                else:shutil.copytree(p,folder/p.name)
        board=folder/file
        board.write_bytes(raw)
        report=out/(rev+'_DRC.json')
        print(rev,run('kicad-cli','pcb','drc','--refill-zones','--all-track-errors','--schematic-parity','--exit-code-violations','--format','json','-o',report,board).split('Saved')[0].strip())
        drc=json.loads(report.read_text())
        assert all(not drc[k] for k in ['schematic_parity','unconnected_items','violations'])
        run(os.environ.get('PCBNEW_PYTHON','/usr/bin/python3'),code/'dump.py',board,folder/'Copper.json')
        export=folder/'CAM'
        export.mkdir()
        layers='F.Cu,In1.Cu,In2.Cu,B.Cu,F.Mask,B.Mask,F.Paste,B.Paste,Edge.Cuts,F.Silkscreen,B.Silkscreen'
        run('kicad-cli','pcb','export','gerbers','--check-zones','--no-protel-ext','-l',layers,'-o',str(export)+'/',board)
        run('kicad-cli','pcb','export','drill','-o',str(export)+'/',board)
    print(run('kicad-cli','sch','erc','--format','json','--exit-code-violations','-o',out/'ERC.json',(after/file).with_suffix('.kicad_sch')).split('Saved')[0].strip())
    a,b=[json.loads((d/'Copper.json').read_text()) for d in (before,after)]
    for k in ['vias','pads','fills']:
        assert a[k]==b[k]
        print(k,len(a[k]),'identical')
    diffs=[]
    for tag,source,target in [('before',a,b),('after',b,a)]:
        changes=[t for t in source['tracks'] if t not in target['tracks']]
        assert len(changes)==3 and all(t[:2]==['/D_N',4] and t[-1]==.20 for t in changes)
        print(tag,'changed segments',changes)
    gerbers=sorted((before/'CAM').glob('*.gbr'))
    drills=sorted((before/'CAM').glob('*.drl'))
    assert len(gerbers)==11 and len(drills)>=1
    for p in gerbers+drills:
        a1,a2=clean(p),clean(after/'CAM'/p.name)
        if a1!=a2:
            diffs.append(p.name)
            print('\n'.join(difflib.unified_diff(a1,a2,'before','10B',n=2)))
        else: print(p.name,'identical after removing creation timestamps')
    assert len(diffs)==1 and diffs[0].endswith('B_Cu.gbr'),diffs
    print('Only B.Cu differs.',len(gerbers),'Gerbers and',len(drills),'drill files compared.')
    run(sys.executable,code/'maps.py')
    for p in Path('Figures').glob('*.png'):shutil.copyfile(p,root/'Figures'/p.name)
    summary=[]
    for rev,folder in [('Baseline',before),('Integrated',after)]:
        if rev=='Integrated':shutil.copyfile(folder/'Copper.json',before/'Copper.json')
        print(rev,run(sys.executable,code/'geometry.py'))
        dest=root/'Data'/rev
        dest.mkdir(exist_ok=True)
        for p in Path('Results').glob('*.csv'):shutil.copyfile(p,dest/p.name)
        paths={p['pin']:float(p['planar_mm']) for p in csv.DictReader(open(dest/'Paths.csv'))}
        dm=next(p for p in csv.DictReader(open(dest/'Groups.csv')) if p['net']=='/D_N' and p['layer']=='4')
        summary.append(dict(revision=rev,**dm,A_skew_mm=paths['A7']-paths['A6'],B_skew_mm=paths['B7']-paths['B6']))
    assert float(summary[1]['ref_margin_mm'])>.10 and float(summary[1]['other_unbacked_area_mm2'])==0
    assert float(summary[0]['other_unbacked_area_mm2'])>0
    with (root/'Data'/'Route_delta.csv').open('w',newline='') as fh:
        writer=csv.DictWriter(fh,fieldnames=summary[0])
        writer.writeheader()
        writer.writerows(summary)
    print('PASS')
if __name__=='__main__':
    here=Path.cwd()
    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        try:
            with (out/'Verification.txt').open('w') as log,redirect_stdout(log):check()
        finally:os.chdir(here)
    print('Verified. See Checks/Verification.txt')
