from typing import Any, List, Union

def onValueChange(cur: Union[Par, List[Par]], prev: Union[Any, List[Any]]):
	parent.elem.UpdateFields(cur, [op(f'numDisplay_{channel}').par.text for channel in 'rgb'])
