# tiny ONNX interpreter on torch: convolutions in bf16, the rest in float32
import onnx,torch,torch.nn.functional as F,numpy as np
from onnx import numpy_helper as H,helper
class Fast:
  def __init__(s,path):
    g=onnx.load(path).graph;s.c={i.name:torch.from_numpy(H.to_array(i).copy()) for i in g.initializer};s.out=g.output[0].name;s.n=[]
    use={}
    for i,n in enumerate(g.node):
      for x in n.input:use[x]=i
    for i,n in enumerate(g.node):
      a={x.name:helper.get_attribute_value(x) for x in n.attribute}
      if n.op_type=='Constant':s.c[n.output[0]]=torch.from_numpy(H.to_array(a['value']).copy());continue
      if n.op_type=='Conv':
        for x in n.input[1:]:s.c[x]=s.c[x].to(torch.bfloat16)
      s.n.append((n.op_type,a,list(n.input),list(n.output),[x for x in set(n.input) if use[x]==i and x not in s.c]))
  @torch.inference_mode()
  def __call__(s,**inp):
    v=dict(s.c);v.update({k:torch.from_numpy(np.asarray(x)) for k,x in inp.items()})
    for op,a,i,o,free in s.n:
      x=[v[k] if k else None for k in i];X=x[0]
      if op=='Conv':
        d=X.ndim-2;p=a.get('pads',[0]*2*d);assert p[:d]==p[d:]
        r=(F.conv2d if d==2 else F.conv3d)(X.to(torch.bfloat16),x[1],x[2] if len(x)>2 else None,a.get('strides',1),p[:d],a.get('dilations',1),a.get('group',1)).float()
      elif op=='Add':r=X+x[1]
      elif op=='Sub':r=X-x[1]
      elif op=='Mul':r=X*x[1]
      elif op=='Div':r=X/x[1]
      elif op=='Pow':r=X**x[1]
      elif op=='Exp':r=X.exp()
      elif op=='Relu':r=X.relu()
      elif op=='LeakyRelu':r=F.leaky_relu(X,a.get('alpha',.01))
      elif op=='Sigmoid':r=X.sigmoid()
      elif op=='Softmax':r=X.softmax(a.get('axis',-1))
      elif op=='Concat':r=torch.cat(x,a['axis'])
      elif op=='Reshape':r=X.reshape([X.shape[k] if z==0 else z for k,z in enumerate(x[1].tolist())])
      elif op=='Transpose':r=X.permute(a['perm'])
      elif op=='Tile':r=X.repeat(x[1].tolist())
      elif op=='Unsqueeze':
        r=X
        for z in sorted(x[1].tolist()):r=r.unsqueeze(z)
      elif op=='ReduceSum':r=X.sum(tuple(x[1].tolist()),keepdim=bool(a.get('keepdims',1)))
      elif op=='InstanceNormalization':r=F.instance_norm(X,weight=x[1],bias=x[2],eps=a.get('epsilon',1e-5))
      elif op=='AveragePool':
        k=a['kernel_shape'];r=(F.avg_pool2d if len(k)==2 else F.avg_pool3d)(X,k,a.get('strides'))
      elif op=='DepthToSpace':
        assert a.get('mode',b'DCR')==b'CRD',a;r=F.pixel_shuffle(X,a['blocksize'])
      elif op=='Resize':
        assert a['mode']==b'nearest',a
        sz=x[3].tolist()[2:] if len(x)>3 and x[3] is not None and x[3].numel() else [int(q*z) for q,z in zip(X.shape[2:],x[2].tolist()[2:])];r=F.interpolate(X,size=sz,mode='nearest')
      elif op=='GridSample':r=F.grid_sample(X,x[1],mode='bilinear',padding_mode=a.get('padding_mode',b'zeros').decode(),align_corners=bool(a.get('align_corners',0)))
      else:raise Exception(op)
      v[o[0]]=r
      for k in free:v.pop(k,None)
    return v[s.out].numpy()
