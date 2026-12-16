from params import ROOT,P
d=ROOT/'firmware/scale/src'
for name,values in [('pins',P['pins']),('settings',P['scale'])]:
    (d/(name+'.h')).write_text('#pragma once\n'+''.join(f'constexpr auto BC_{k.upper()} = {v};\n' for k,v in values.items()))
