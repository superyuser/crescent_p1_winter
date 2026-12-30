set -eu
mkdir -p main f1 review upload/rigid upload/F1
B="$P/crescent_p1_winter_21F.kicad_pcb"
S="$P/crescent_p1_winter_21F.kicad_sch"
F="$P/NFC/Flex/crescent_p1_winter_F1.kicad_pcb"
kicad-cli sch erc --severity-all --exit-code-violations -o review/Main_ERC.txt "$S" 
kicad-cli pcb drc --severity-all --schematic-parity --refill-zones --exit-code-violations -o review/Main_DRC.txt "$B"
kicad-cli pcb drc --severity-all --exit-code-violations -o review/F1_DRC.txt "$F"
kicad-cli pcb export gerbers --check-zones -o main/ -l F.Cu,In1.Cu,In2.Cu,B.Cu,F.Paste,B.Paste,F.Mask,B.Mask,F.Silkscreen,B.Silkscreen,Edge.Cuts "$B"
kicad-cli pcb export drill --excellon-separate-th --excellon-units mm --excellon-oval-format alternate --generate-report --report-path review/Drill.txt -o main/ "$B"
kicad-cli pcb export gerbers -o f1/ -l F.Cu,F.Mask,Edge.Cuts "$F"
kicad-cli pcb export pos --exclude-dnp --format csv --units mm -o raw_pos.csv "$B"
kicad-cli sch export netlist --format kicadxml -o signal.xml "$S"
