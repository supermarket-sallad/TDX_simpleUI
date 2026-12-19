def onHoverStartGetAccept(comp, info):
	return bool(parent.tui.MenuOptionsText(info['dragItems'][0]))

def onDropGetResults(comp, info):
	comp.par.text.val = parent.tui.MenuOptionsText(info['dragItems'][0])
	return {'droppedOn': comp}
