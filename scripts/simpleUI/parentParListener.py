from typing import Any

def onValueChange(par: Par, prev: Any):
	if par.name in ('Width', 'Expanded', 'Rowheight', 'Verticalspacing', 'Horizontalspacing', 'Stackelements', 'Currentpage'):
		parent.tui.Relayout()
		
	elif par.name == 'Knobsensitivity':
		for knob in parent.tui.findChildren(depth=1, tags=['knob']):
			knob.Sensitivity = par.eval()
	elif par.name == 'Midimap':
		if par.eval():
			parent.tui.par.Editmode = False
		else:
			parent.tui.op('midiMap').Disarm()
	
	elif par.name == 'Editmode' and par.eval():
		parent.tui.par.Midimap = False
		
	elif par.name == "Inheritcolor":
		parent.tui.ChangeColorTable()	

def onPulse(par: Par):
	if par.name == 'Loadfromconfig':
		parent.tui.LoadLayout(parent.tui.par.Configdat.eval())
	elif par.name == 'Savecurrentconfig':
		parent.tui.SaveCurrentLayout()
	elif par.name == 'Removeallmidimappings':
		parent.tui.op('midiMap').RemoveAllMappings()
	elif par.name == 'Clearcurrentlayout':
		parent.tui.ClearCurrentLayout()
	elif par.name == 'Opencoloreditor':
		parent.tui.op('colors').openParameters(alwaysOnTop=True)
	elif par.name == 'Help':
		op('help_script').run()
