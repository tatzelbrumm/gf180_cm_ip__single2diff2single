import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import logic_sheet
R = os.path.normpath(os.path.join(HERE, '../../..'))
STD = [('VDD', 'vdd3', 100, -20), ('VSS', 'vss', 120, 20)]
RAILS = {c: STD for c in ('std_nand2_2', 'std_nor2_2', 'std_inv_2', 'std_mux4_2', 'std_tieh_4', 'std_tiel_4')}
RAILS['s16_ls5'] = [('vdd3', 'vdd3', 130, -20), ('vdd5', 'vdd5', 150, -40), ('vss', 'vss', 170, 20)]
def col_of(nm, d, L):
    return 99 if d['sym'].endswith('s16_ls5.sym') else None
def main(orig, netlist, out):
    t = time.time()
    f = logic_sheet.build(orig, netlist, 's16_sm_decoder', out, ['vdd3', 'vdd5', 'vss'], RAILS, outdirs=('Y', 'ONE', 'ZERO', 'out', 'out_b'),
                          col_of=col_of, gap=int(os.environ.get('GAP', '120')))
    print('time', round(time.time() - t, 1))
if __name__ == '__main__': main(*sys.argv[1:4])
