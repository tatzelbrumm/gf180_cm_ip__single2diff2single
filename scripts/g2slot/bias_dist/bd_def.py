# definition of the new bias_dist_pd (13 Dec): shared by the netlist and sheet generators
SRC = {  # source: (vpg, vpc, mirror W L nf, cascode W L nf)
 'oa':  ('vpg_oa','vpc_oa', ('80u','4u',20), ('20u','1u',5)),
 'bg':  ('vpg_bg','vpc_bg', ('24u','4u',4),  ('12u','1u',2)),
 'hb':  (None,None,          ('24u','4u',4),  ('12u','1u',2)),
 'ext': ('vpg_e','vpc_e',    ('24u','4u',4),  ('12u','1u',2)),
}
# outputs: (name, select group, receiver of hb, output switch gate or None, sources)
OUT = [
 ('irb',  'irb', 'h1', 'en_rb_b',  ['oa','bg','hb','ext']),
 ('ivcm', 'vcm', None, None,       ['bg']),   # owner 13 Dec: vcm from the bandgap whenever the replica runs
 ('s2d_iref','s2d','h0','bch_s2d_b',['oa','bg','hb','ext']),
 ('d2s_iref','d2s','h0','bch_d2s_b',['oa','bg','hb','ext']),
 ('iref', 'iref', None, None,      ['oa','bg']),
]
GROUPS = [('irb',['oa','bg','hb','ext']),('s2d',['oa','bg','hb','ext']),('d2s',['oa','bg','hb','ext']),('iref',['oa','bg'])]
SELS = [f'{g}_{s}{b}' for g,ss in GROUPS for s in ss for b in ('','_b')]
PORTS = ['vdd','vss','vpg_oa','vpc_oa','vpg_bg','vpc_bg','iin_h0','en_h0','iin_h1','en_h1','iin_e','en_e',
         'irb','ivcm','s2d_iref','d2s_iref','iref','en_rb_b','bch_s2d_b','bch_d2s_b'] + SELS
def gates(src, hb):
    if src=='hb': return f'vpg_{hb}', f'vpc_{hb}'
    return SRC[src][0], SRC[src][1]
def devices():
    """list of (name, model, d, g, s, b, W, L, nf)"""
    D=[]
    for out,grp,hb,sw,srcs in OUT:
        dnode = f'd_{out}' if sw else out
        for s in srcs:
            vpg,vpc=gates(s,hb); (mw,ml,mn),(cw,cl,cn)=SRC[s][2],SRC[s][3]
            D.append((f'PM_{out}_{s}','pfet_06v0',f'c_{out}_{s}',vpg,'vdd','vdd',mw,ml,mn))
            pcg = 'vpc_bg' if grp == 'vcm' else f'vpcl_{grp}_{s}'   # ivcm: cascode gate straight on vpc_bg
            D.append((f'PC_{out}_{s}','pfet_06v0',dnode,pcg,f'c_{out}_{s}','vdd',cw,cl,cn))
        if sw: D.append((f'PS_{out}','pfet_06v0',out,sw,dnode,'vdd','4u','1u',1))
    for g,ss in GROUPS:
        for s in ss:
            hb = 'h1' if g=='irb' else 'h0'
            vpc = gates(s,hb)[1]; sel=f'{g}_{s}'
            D.append((f'TN_{g}_{s}','nfet_06v0',vpc,sel,f'vpcl_{g}_{s}','vss','1u','1u',1))
            D.append((f'TP_{g}_{s}','pfet_06v0',vpc,f'{sel}_b',f'vpcl_{g}_{s}','vdd','1u','1u',1))
            D.append((f'PU_{g}_{s}','pfet_06v0',f'vpcl_{g}_{s}',sel,'vdd','vdd','1u','1u',1))
    for r in RX:
        # l2-slot BACKANNOTATION section 11 (3ae022ef; l1-nmos-arrays bd_rx_nmos_sw 9556729f): MN1 / MN2 as two 3 um
        # islands each (nf 2, common centroid MN1 MN2 MN2 MN1) and one end dummy per side (W 1u L 6u, G = iin)
        D+= [(f'MN1_{r}','nfet_06v0',f'iin_{r}',f'iin_{r}','vss','vss','6u','6u',2),
             (f'MN2_{r}','nfet_06v0',f'n2_{r}',f'iin_{r}','vss','vss','6u','6u',2),
             (f'MDA_{r}','nfet_06v0','vss',f'iin_{r}','vss','vss','1u','6u',1),
             (f'MDB_{r}','nfet_06v0','vss',f'iin_{r}','vss','vss','1u','6u',1),
             (f'MSN_{r}','nfet_06v0',f'vpc_{r}',f'en_{r}',f'n2_{r}','vss','1u','1u',1),
             (f'MPR_{r}','pfet_06v0',f'vpg_{r}',f'vpg_{r}','vdd','vdd','24u','4u',4),
             (f'MPRC_{r}','pfet_06v0',f'vpc_{r}',f'vpc_{r}',f'vpg_{r}','vdd','12u','1u',2),
             (f'MSP_{r}','pfet_06v0',f'vpg_{r}',f'en_{r}','vdd','vdd','1u','1u',1)]
    # PMOS end dummies (l2-slot fabf2cc5 / p3block _BD3_DUM, l1-pmos-arrays 3fec6251): D = S = B = vdd
    DCWG = {'h0': 'vpcl_s2d_hb', 'h1': 'vpcl_irb_hb', 'e': 'vpcl_irb_ext'}
    for r in RX:
        D += [(f'DM_{r}','pfet_06v0','vdd',f'vpg_{r}','vdd','vdd','4u','4u',4),
              (f'DCW_{r}','pfet_06v0','vdd',DCWG[r],'vdd','vdd','1u','1u',1),
              (f'DCE_{r}','pfet_06v0','vdd',f'vpc_{r}','vdd','vdd','1u','1u',1)]
    for side in ('l','r'):
        D += [(f'DOA_{side}','pfet_06v0','vdd','vpg_oa','vdd','vdd','4u','4u',4),
              (f'DBG_{side}','pfet_06v0','vdd','vpg_bg','vdd','vdd','4u','4u',4)]
    return D
RX = ['h0','h1','e']
