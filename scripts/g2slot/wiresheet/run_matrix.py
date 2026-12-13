import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import logic_sheet
RAILS = {'s16_sm_decoder': [('vdd3', 'vdd3', 160, -20), ('vdd5', 'vdd5', 180, -60), ('vss', 'vss', 200, 20)],
         'xgate': [('vdd', 'vdd5', 80, -20), ('vss', 'vss', 100, 20)],
         'ppolyf_u_1k_6p0': [('B', 'vss', -60, 0)],
         'nfet_06v0': [('S', 'vss', 60, 20), ('B', 'vss', 60, 0)]}
RIGHT = {'outp', 'vinp', 'outn', 'vinn', 'vcm', 'vref', 'bus3', 'rx_ext_in', 'vcm_rb', 'vref_rb', 'vbias'}
def col_of(nm, d, L):
    return 0 if d['sym'].endswith('s16_sm_decoder.sym') else 1
def main(orig, netlist, out):
    t = time.time()
    logic_sheet.build(orig, netlist, 's16_switch_matrix', out, ['vdd3', 'vdd5', 'vss'], RAILS,
                      outdirs=('Y', 'out'), col_of=col_of, gap=int(os.environ.get('GAP', '160')), right=RIGHT)
    print('time', round(time.time() - t, 1))
if __name__ == '__main__': main(*sys.argv[1:4])
