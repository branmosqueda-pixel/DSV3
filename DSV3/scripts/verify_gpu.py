try:
    import torch
except ImportError as exc:
    raise SystemExit('PyTorch is not installed in this environment.') from exc
print('PyTorch:', torch.__version__)
print('CUDA available:', torch.cuda.is_available())
if torch.cuda.is_available():
    print('Device:', torch.cuda.get_device_name(0))
    x=torch.randn(1024,1024,device='cuda')
    print('GPU smoke test:', float((x@x).mean()))
else:
    print('CPU mode is valid for all required exercises; use reduced batch sizes.')
