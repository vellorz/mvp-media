# sth r31: clean the character ID masks before the ink ring / cream wrap / key rim are grown from them.
# Under motion blur (whips, fast moves) Cycles writes IndexOB per sample with the 0.5 alpha threshold, so a moving card's mask is
# speckle; every speck grew its own ink+wrap ring (verifier Dec 2: dotted, beaded bodies on every whip, S06 top hat, S02 arm).
# Closing (dilate C, erode C) joins the speckle into the smeared silhouette; opening (erode O, dilate O) drops lone specks.
# Static cards are solid masks: closing only fills notches narrower than 2C px, opening only removes parts thinner than 2O px.
import bpy, os
C=int(os.environ.get('R31_CLOSE','4')); O=int(os.environ.get('R31_OPEN','2'))
def clean_mask(nt, node, tag):
    outs=[(l.to_node,l.to_socket) for l in list(nt.links) if l.from_node==node]
    if not outs: return 0
    x=node.outputs[0]; prev=None
    for i,d in enumerate((C,-C,-O,O)):
        if d==0: continue
        n=nt.nodes.new('CompositorNodeDilateErode'); n.name=f'r31_{tag}_{i}'; n.mode=os.environ.get('R31_MODE','DISTANCE'); n.distance=d
        nt.links.new(x,n.inputs[0]); x=n.outputs[0]
    for tn,ts in outs:
        for l in list(nt.links):
            if l.from_node==node and l.to_socket==ts: nt.links.remove(l)
        nt.links.new(x,ts)
    return len(outs)
def apply_r31(sc):
    nt=sc.node_tree; done={}
    for n in list(nt.nodes):
        if n.type=='ID_MASK' and n.index in (7,10): done[n.name]=clean_mask(nt,n,str(n.index))
    print('R31_COMP',done,'close',C,'open',O)
