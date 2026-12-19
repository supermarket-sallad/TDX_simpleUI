def onShortcut(dat: keyboardinDAT, shortcutName: str, time: int):
	if shortcutName.endswith('shift.e'):
		parent.tui.par.Editmode = not parent.tui.par.Editmode.eval()
	elif shortcutName.endswith('shift.m'):
		parent.tui.par.Midimap = not parent.tui.par.Midimap.eval()
	elif shortcutName.endswith('shift.b'):
		parent.tui.op('builder').Open()
		
def onKey(dat, info):
	return
