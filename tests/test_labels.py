from pathlib import Path
import sys,unittest
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'hub/tools'))
import convert_labels as c

class LabelTests(unittest.TestCase):
    def test_menus_label_places_match_the_converter(self):
        source=(ROOT/'common/slot_render.h').read_text(encoding='utf-8')
        row=source.split('slot_labels[SLOT_KINDS][4] = {{')[1].split('}}')[0].split('},{')
        for text,shape in zip(row,('GBA','GB','GBC','TALL','RUMBLE')):
            self.assertEqual([int(v) for v in text.split(',')],[round(v/3) for v in c.SPECS[shape][1]])

if __name__=='__main__':unittest.main()
