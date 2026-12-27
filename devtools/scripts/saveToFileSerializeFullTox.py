"""
Serializes a full COMP to JSON: every nested operator with its parameters
(values, expressions, binds, exports), wires, flags, layout, DAT contents,
storage and custom parameter definitions. Also saves the .tox next to it.

Writes to <Filename>_serialized_full.json, so the output of saveToFile.py
(<Filename>_serialized.json, top level custom parameters only) is untouched.

Parameters left at their defaults are omitted, except custom parameters.
Not included, but listed or flagged so nothing goes missing silently:
	- the bytes of virtual files (see "virtualFiles")
	- data held in locked TOPs / CHOPs / SOPs / POPs (see "lock" in "flags")
"""

import json
import TDJSON

FORMAT_VERSION = 1

# Not every operator has every flag, missing ones are skipped.
FLAGS = (
	'activeViewer', 'allowCooking', 'bypass', 'cloneImmune', 'display',
	'expose', 'lock', 'pickable', 'render', 'showCustomOnly', 'showDocked',
	'viewer',
)


def toJSONValue(value, depth=0):
	"""Convert any python value to something json can store."""
	if value is None or isinstance(value, (bool, int, float, str)):
		return value
	if isinstance(value, OP):
		return {'$op': value.path}
	if depth < 20:
		if isinstance(value, dict):
			return {str(k): toJSONValue(v, depth + 1) for k, v in value.items()}
		if isinstance(value, (list, tuple)):
			return [toJSONValue(v, depth + 1) for v in value]
	# No repr(): it can hold memory addresses, which would change on every save.
	return {'$unserializable': type(value).__name__}


def serializePar(par):
	mode = par.mode.name
	data = {'mode': mode}
	if mode == 'CONSTANT':
		data['val'] = toJSONValue(par.val)
	elif mode == 'EXPORT':
		source = par.exportSource
		data['exportOP'] = par.exportOP.path if par.exportOP else None
		data['exportSource'] = getattr(source, 'name', None)

	# Kept in every mode: a parameter remembers inactive expressions.
	if par.expr:
		data['expr'] = par.expr
	if par.bindExpr:
		data['bindExpr'] = par.bindExpr
	return data


def serializePars(o):
	pars = {}
	sequences = {}
	for par in o.pars():
		if par.sequence is not None:
			sequences[par.sequence.name] = par.sequence.numBlocks

		mode = par.mode.name
		if par.isPulse and mode == 'CONSTANT':
			continue
		if par.isCustom or not par.isDefault or mode != 'CONSTANT':
			pars[par.name] = serializePar(par)
	return pars, sequences


def serializeWires(connectors):
	"""Wires going into an operator. Wired operators are always siblings."""
	wires = []
	for connector in connectors:
		for source in connector.connections:
			wires.append({
				'input': connector.index,
				'from': source.owner.name,
				'output': source.index,
			})
	return wires


def serializeDAT(dat):
	if dat.isTable:
		return {'table': [[cell.val for cell in row] for row in dat.rows()]}
	return {'text': dat.text}


def serializeOP(o, isRoot=False):
	data = {
		'name': o.name,
		'type': o.OPType,
		'position': [o.nodeX, o.nodeY],
		'size': [o.nodeWidth, o.nodeHeight],
		'color': [round(c, 4) for c in o.color],
		'flags': {},
	}
	for flag in FLAGS:
		value = getattr(o, flag, None)
		if value is not None:
			data['flags'][flag] = value

	if o.comment:
		data['comment'] = o.comment
	if o.tags:
		data['tags'] = sorted(o.tags)
	if o.dock:
		data['dock'] = o.dock.name

	if o.customPages:
		data['customPars'] = TDJSON.opToJSONOp(o, forceAttrLists=True)
	pars, sequences = serializePars(o)
	if sequences:
		data['sequences'] = sequences
	if pars:
		data['pars'] = pars
	if o.storage:
		data['storage'] = toJSONValue(o.storage)

	# Wires on the root lead outside of the tox.
	if not isRoot:
		wires = serializeWires(o.inputConnectors)
		if wires:
			data['inputs'] = wires

	if o.isDAT:
		data['content'] = serializeDAT(o)

	if o.isCOMP:
		if not isRoot:
			wires = serializeWires(o.inputCOMPConnectors)
			if wires:
				data['inputCOMPs'] = wires
		if o.vfs:
			data['virtualFiles'] = [
				{'name': f.name, 'size': f.size} for f in o.vfs]
		children = o.findChildren(depth=1, includeUtility=True)
		if children:
			# Sorted, to keep diffs between saves small.
			data['children'] = [
				serializeOP(child) for child in sorted(children, key=lambda c: c.name)]
	return data


def prepareComp(comp):
	comp.CreateLayoutFromJSON('[]')
	comp.op('colors').par.Colortheme.val = 'dark'
	for template in comp.op('TEMPLATE_COMPONENTS').findChildren(tags=['tuiElement']):
		if template.par['Expanded'] is not None:
			template.par.Expanded = False
		if template.par['Menuoptions'] is not None:
			template.par['Menuoptions'] = 'a'
		template.allowCooking = False

	comp.resetNodeSize()
	if parent().par.Defaultparams.eval():
		comp.resetPars(includeBuiltin=False)


comp = parent().par.Readfromcomp.eval()
folder = parent().par.Savepath.eval()
name = parent().par.Filename.eval() + "_full"

if comp:
	prepareComp(comp)

	serialized = {
		'formatVersion': FORMAT_VERSION,
		'touchdesigner': f'{app.version}.{app.build}',
		'path': comp.path,
		'root': serializeOP(comp, isRoot=True),
	}
	op('serializedTox').text = json.dumps(serialized, indent='\t', ensure_ascii=False)

	if folder and name:
		op('serializedTox').save(f'{folder}/{name}_serialized_full.json', append=False, createFolders=False)
		comp.save(f'{folder}/{name}.tox')
