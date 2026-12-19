from typing import Any

def onValueChange(par: Par, prev: Any):
	parent.editor.EditElement(par.eval())
