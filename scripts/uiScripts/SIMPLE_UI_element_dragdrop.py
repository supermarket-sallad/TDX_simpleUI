def onHoverStartGetAccept(comp, info):
	element = parent.tui.FindElementFromChild(comp)
	if element is None: return False
	item = info['dragItems'][0]
	par = parent.tui.GetParFromPanel(comp)
	if par is not None and par.style in ('CHOP', 'TOP'):
		return getattr(item, 'family', None) == par.style

	if not parent.tui.par.Editmode.eval() or element.par['Menuoptions'] is None: return False
	isOwnPar = getattr(item, 'owner', None) == parent.tui and item.name == element.par.Parname.eval()
	return not isOwnPar and bool(parent.tui.MenuOptionsText(item))

def onDropGetResults(comp, info):
	item = info['dragItems'][0]
	par = parent.tui.GetParFromPanel(comp)
	if par is not None and par.style in ('CHOP', 'TOP'):
		par.val = item
	else:
		# delayed, so the message box doesn't open in the middle of the drop
		run('args[0].ReplaceMenuOptions(args[1], args[2])',
			parent.tui, parent.tui.FindElementFromChild(comp), item, delayFrames=1)
	return {'droppedOn': comp}

def onDragStartGetItems(comp, info):
	if not parent.tui.par.Editmode.eval(): return []
	element = parent.tui.FindElementFromChild(comp)
	if element is None: return []
	par = parent.tui.parGroup[element.par.Parname]
	return [] if par is None else [par]
