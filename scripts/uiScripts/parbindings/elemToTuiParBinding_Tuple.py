from typing import Any, List, Union

def onValueChange(cur: Union[Par, List[Par]], prev: Union[Any, List[Any]]):
	parent.tui.SyncElement(parent.elem, cur)
