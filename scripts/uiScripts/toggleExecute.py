def onOffToOn(panelValue: PanelValue):
	par = parent.elem.par
	if panelValue.name == 'lselect':
		par.Val = not par.Val.eval()
	elif panelValue.name == 'rselect':
		par.Val = par.Default.eval()
