from typing import Dict
from difflib import get_close_matches

CUTOFF = 0.1

def onValueChange(comp: textCOMP, value: str, prevValue: str):
	matches = get_close_matches(value.lower(), parent.tui.ElementTypes(), n=1, cutoff=CUTOFF)
	match = matches[0] if matches else ''
	if match:
		comp.par.Iscorrect = True
	elif not value:
		comp.par.Iscorrect = False
	comp.op('ghost_text').par.text = f'[{match}]' if value else ''
	parent.builder.SetDefaultsFromType(match)

def onFocusEnd(comp: textCOMP, info: Dict[str, str]):
	comp.op('ghost_text').par.text = ''
	matches = get_close_matches(comp.par.text.eval().lower(), parent.tui.ElementTypes(), n=1, cutoff=CUTOFF)
	if matches:
		comp.par.text.val = matches[0]
