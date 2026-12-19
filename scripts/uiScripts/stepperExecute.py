def onOffToOn(panelValue: PanelValue):
	par = parent().par
	if panelValue.owner.name == 'decr' and par.Val > par.Rangex:
		par.Val -= 1
	elif panelValue.owner.name == 'incr' and par.Val < par.Rangey:
		par.Val += 1
