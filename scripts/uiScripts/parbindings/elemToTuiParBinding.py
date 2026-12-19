from typing import Any
'''
every child fucking cooks if a parameter is moved, and it is referenced/bound/connected somewhere, 
I have no idea if this is salvageable, but this means that more elements = less performance.
this mitigates it, but only is the element isn't used anywhere in the network - making it a very silly optimization :/
'''

def onValueChange(par: Par, prev: Any):
	parent.tui.SyncElement(parent.elem, par)
