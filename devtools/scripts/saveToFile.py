import TDJSON

comp = parent().par.Readfromcomp.eval()
folder = parent().par.Savepath.eval()
name = parent().par.Filename.eval()

if comp:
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

	serialized = TDJSON.opToJSONOp(comp, extraAttrs='*', forceAttrLists=True)
	op('serializedTox').text = TDJSON.jsonToText(serialized)

	if folder and name:
		op('serializedTox').save(f'{folder}/{name}_serialized.json', append=False, createFolders=False)
		comp.save(f'{folder}/{name}.tox')
