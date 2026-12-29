exec(open(GDR+'dvig3.py').read());EKSP=(.62,.6)
def SOST(t,f):
    u=ss(t,T.TPA-.45,T.TPA+.75) if 'ss' in globals() else max(0,min(1,(t-T.TPA+.45)/1.2));m=bpy.data.materials['lwh'].node_tree.nodes['Principled BSDF'].inputs['Base Color'];m.default_value=(.55+(.95-.55)*u,.54+(.06-.54)*u,.60+(.34-.60)*u,1)
