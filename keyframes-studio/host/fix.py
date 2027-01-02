import onnx
m=onnx.load('m/warping_spade-fix.onnx')
n3=[n for n in m.graph.node if n.op_type=='GridSample3D']
for n in n3:print(n.domain,[(a.name,onnx.helper.get_attribute_value(a)) for a in n.attribute])
print([ (o.domain,o.version) for o in m.opset_import],sorted({n.op_type for n in m.graph.node}))
for n in m.graph.node:
  if n.op_type=='GridSample3D':n.op_type='GridSample';n.domain=''
  if n.op_type=='GridSample':
    for a in n.attribute:
      if a.name=='mode':a.s={b'bilinear':b'linear',b'bicubic':b'cubic'}.get(a.s,a.s)
del m.opset_import[:];m.opset_import.append(onnx.helper.make_opsetid('',20))
onnx.save(m,'m/warp20.onnx')
