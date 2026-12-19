# SIMPLE_UI – User Guide

SIMPLE_UI is a TouchDesigner component. Use it to make a small control panel quickly.

Each control on the panel is an **element** (for example, a slider). Each element is linked to one **custom parameter** on the SIMPLE_UI component. When you move the element, the parameter changes. When the parameter changes, the element changes too.

You can use the panel in different ways:

- Show it as a panel in the network editor.
- Put it inside a larger UI (as a child of a container or other panel).
- Do not look at the panel. Use only the custom parameters that it makes, and reference them from other operators.

---

## Requirements

- TouchDesigner 2025 or newer.

## Install

1. Find the file `toxes/SIMPLE_UI.tox`. under `releases` 
2. Drag the file into your TouchDesigner network.
3. To use the panel, turn on the viewer of the component and make it active.

The panel is empty at first. You add the elements yourself.

---

## Quick start

This example makes one slider and uses it in your network.

1. Click **[add]** in the header of the panel. The builder window opens.
2. In the **type** field, type `slider`, or use the menu on the right. to select type.
3. In the **label** field, type `amp`.
4. Click **APPEND**, or push **Enter**.

The panel now has a slider. The component has a new parameter page, **PARAMS 0**, with a parameter named `Amp`. To change the label later, use [Edit Mode](#edit-mode).

To use the value, reference the parameter from another operator. For example:

```python
op('SIMPLE_UI').par.Amp
```

Replace `SIMPLE_UI` with the name of the component in your network. You can also use the CHOP output of the component.

---

## Element types

### Controls

| Type              | What it does                                                                                                                                      | Parameter type |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- | -------------- |
| `slider`          | Sets a number in a range. Drag left or right, or type a number in the number field.                                                               | Float          |
| `slider-vertical` | The same as `slider`, but you drag up or down.                                                                                                    | Float          |
| `knob`            | Sets a number in a range. Drag up or down, or type a number in the number field.                                                                  | Float          |
| `stepper`         | Sets a whole number. Click the minus or plus button to go down or up by 1. The buttons stop at the ends of the range. You can also type a number. | Int            |
| `toggle`          | Switches between on and off. Click to change.                                                                                                     | Toggle         |
| `button`          | Is on only while you push it.                                                                                                                     | Momentary      |
| `menu`            | Selects one option from a list. Click the menu to open or close the list.                                                                         | Menu           |
| `radio-buttons`   | Selects one option. All options are always visible, with up to 4 in each row.                                                                     | Menu           |
| `string`          | Holds text. Type the text. The value changes when you stop editing.                                                                               | String         |
| `colorpicker`     | Sets a color.                                                                                                                                     | RGB            |

Dragging a `slider`, `slider-vertical` or `knob` rounds the value to 2 decimals.

### Displays and layout

| Type          | What it does                                                                                                        | Parameter type    |
| ------------- | ------------------------------------------------------------------------------------------------------------------- | ----------------- |
| `meter`       | Shows a number as a bar. You cannot drag it. To give it a value, set its parameter, for example with an expression. | Float             |
| `chop-viewer` | Shows the channels of a CHOP.                                                                                       | CHOP              |
| `top-viewer`  | Shows the image of a TOP.                                                                                           | TOP               |
| `divider`     | An empty row with an optional label. Use it to put elements into groups.                                            | Header (no value) |

### Color picker

1. Click the color swatch to open the picker.
2. Drag on the color wheel to set the hue and saturation.
3. Drag on the slider next to the wheel to set the brightness.
4. Click somewhere else, or click the swatch again to close the picker.

The parameter does not change while you drag. It changes in step 4.

You can also type the color in the fields of the element. The parameter **Color Picker Input Mode** (page **STYLE**) sets what the fields show:

| Mode | Fields |
|---|---|
| `rgb` | Red, green and blue, from 0 to 1. |
| `rgb255` | Red, green and blue, from 0 to 255. |
| `hsv` | Hue from 0 to 360, then saturation and value from 0 to 1. |
| `hex` | One field with a hex color, for example `#FF8800`. |

This mode applies to all color pickers on the panel. The parameter itself always holds red, green and blue from 0 to 1.

### CHOP viewer and TOP viewer

A new viewer is empty. It shows the text "drop a CHOP here" or "drop a TOP here". To choose what it shows, do one of these:

- Drag a CHOP or TOP from your network and drop it on the viewer.
- Set the parameter of the viewer on the **PARAMS** page.

The CHOP viewer draws each channel as a horizontal bar. It also shows the lowest and the highest value.

### Reset a value

Right-click a `slider`, `slider-vertical`, `knob` or `toggle` to set it back to its default. Edit Mode and Midi Map must be off, because right-click has a different function in those modes.

---

## Edit Mode

Edit Mode lets you change the layout. While it is on, the panel has a red edge.

To turn Edit Mode on or off, do one of these:

- Click **[edit]** in the header of the panel.
- Push **Ctrl + Shift + E** while the panel has focus.
- Change the **Edit Mode** parameter (page **COMMON**).

Edit Mode and Midi Map cannot be on at the same time. When you turn one on, the other turns off.

To hide the **[edit]** and **[add]** buttons, turn off **Show Edit Mode On UI** (page **COMMON**). Do this so that you don't change the layout by accident. The keyboard shortcuts still work.

### What you can do in Edit Mode

| Action                                 | Result                                  |
| -------------------------------------- | --------------------------------------- |
| Double-click the header                | Opens the builder.                      |
| Click the label of an element and type | Changes the label.                      |
| Double-click an element                | Opens the editor.                       |
| Right-click an element                 | Asks if you want to delete the element. |
| Drag an element out of the panel       | Drags its parameter.                    |
| Drop a menu parameter or a Table DAT on a `menu` or `radio-buttons` | [Replaces its options](#replace-menu-options-by-dropping). |
| Click **+** in the header              | Adds a page.                            |
| Right-click a page button              | Asks if you want to delete the page.    |

**Link an element to another operator.** Turn on Edit Mode. Drag the element out of the panel and drop it on a parameter of another operator. TouchDesigner shows a menu where you choose how to link the two parameters.

---

## Add elements with the builder

### Open the builder

Do one of these:

- Click **[add]** in the header of the panel.
- Push **Ctrl + Shift + B** while the panel has focus.
- Turn on Edit Mode and double-click the header.

### Fill in the fields

| Field | What to enter |
|---|---|
| type | The element type. Select it from the list that opens, or type it. While you type, the builder shows its best match in brackets, for example `[slider]`. When you leave the field, the builder writes the match in the field. |
| label | The text shown on the element. When you select a type, the builder fills in this field. You can change it. |
| parname | The name of the parameter. The builder makes it from the label. You can change it. |
| defaultVal | The default value. Only for `slider`, `slider-vertical`, `knob`, `meter`, `stepper` and `string`. |
| rangeMin, rangeMax | The lowest and the highest value. Only for `slider`, `slider-vertical`, `knob`, `meter`, `stepper` and `chop-viewer`. |
| menuOptions | The options, with spaces between them. Only for `menu` and `radio-buttons`. |

When you select a type, the builder fills in example values. Fields that the type does not use are disabled. Push **Tab** to go to the next field. Disabled fields are skipped.

For `menu` and `radio-buttons`, the first option is the default. A new `toggle` is always off by default.

### Add the element

Push **Enter**, or click **APPEND**.

The new element is added at the end of the **current page**. Its parameter is added to the component. The fields keep their text, so you can add a similar element quickly.

### Tips

**Add many elements at the same time.** The label field accepts a pattern. For example, `gain[1-4]` adds 4 elements: `gain1`, `gain2`, `gain3` and `gain4`. You can also type many labels with spaces between them, for example `red green blue`.

**Labels with spaces.** In the builder, a space starts a new label. `my gain` makes two elements: `my` and `gain`. To get a label with a space, add the element with a label without spaces. Then change the label in Edit Mode (see [Change a label](#change-a-label)).

**Menu options.** The menuOptions field also accepts a pattern. For example, `option1 option[2-3]` gives the options `option1`, `option2` and `option3`.

You can also [drop a menu parameter or a Table DAT](#what-you-can-drop) on the field to fill it in.

**Parameter names.** TouchDesigner has rules for parameter names. SIMPLE_UI changes the name to follow these rules:

- It keeps only letters and digits.
- The first letter is a capital letter. All other letters are lowercase.
- If the name is already used, it adds a number at the end (for example `Gain1`).

Example: the label `low-Cut` gives the parameter name `Lowcut`.

---

## Change or remove elements

### Change a label

1. Turn on Edit Mode.
2. Click the label and type the new text.

This changes only the text on the panel. The name of the parameter stays the same, so your references keep working. `top-viewer` has no label on the panel.

### Use the editor

1. Turn on Edit Mode.
2. Double-click the element. The editor window opens, and shows the label of the element at the top.
3. Change the fields.

| Field | Meaning |
|---|---|
| defaultVal | The default value. |
| rangeMin, rangeMax | The lowest and the highest value. |
| menuOptions | The options, with spaces between them. Patterns are allowed. You can also [drop a menu parameter or a Table DAT](#what-you-can-drop) here. |
| Order | The position on the page. Elements with lower numbers come first. The first element is usually `0`. |
| Page | The page that the element is on. The first page is `0`. |

Fields that the element does not use are disabled. Push **Tab** to go to the next field. Disabled fields are skipped.

MIDI mappings use the new range immediately. If you change **Page**, the parameter moves to the **PARAMS** page with the same number and keeps its value.

### Replace menu options by dropping

You can copy the options of a `menu` or `radio-buttons` element from another operator.

1. Turn on Edit Mode.
2. Drag a menu parameter or a Table DAT from your network and drop it on the element.
3. In the box that opens, select one:

| Button | Result |
|---|---|
| Cancel | Nothing changes. |
| Replace | The element gets the new options. |
| Replace and bind | The element gets the new options, and the dropped parameter is bound to the parameter of the element. When one changes, the other changes too. |

After you drop a menu parameter, the element selects the current value of that parameter. After you drop a table, it selects the first option.

> **NOTE:** **Replace and bind** changes the dropped parameter. If it had an expression, the expression is no longer used. This button is not shown for tables, or for parameters of the same SIMPLE_UI component.

#### What you can drop

- **A menu parameter.** SIMPLE_UI uses the names of the menu items, not their labels. The names are the values that the parameter uses.
- **A Table DAT.** SIMPLE_UI uses the first column. It skips the first row, because it expects a header there.

You can drop the same things on the **menuOptions** field of the builder and the editor. Those fields do not ask you to confirm.

### Remove an element

1. Turn on Edit Mode.
2. Right-click the element.
3. In the box that opens, click **Delete**.

> **CAUTION:** When you delete an element, its parameter is also deleted. All references to this parameter in your project stop working. The MIDI mappings of this element are also deleted.

### How elements are placed

The panel is 8 units wide. Elements are placed from left to right, in their order. An element that does not fit in the row starts a new row. One unit of height is **Row Height** pixels.

| Type | Width x height, in units |
|---|---|
| `slider`, `meter`, `string`, `divider` | 8 x 1 |
| `menu` | 8 x 1. It gets higher when it is open. |
| `colorpicker` | 8 x 1. When it is open: 8 x 5. |
| `radio-buttons` | 8 x 2 or more. It depends on the number of options. |
| `toggle`, `stepper` | 4 x 1 |
| `button` | 2 x 1 |
| `knob` | 2 x 4 |
| `slider-vertical` | 1 x 4 |
| `chop-viewer` | 4 x 4 |
| `top-viewer` | 8 x 8 |

For example, 2 toggles, 4 knobs or 8 vertical sliders fit next to each other.

**Stack elements.** When **Stack Elements** (page **STYLE**) is on, elements also use the empty space below short elements. It is on by default. An element goes into the first free space in the current row, from top to bottom, then from left to right. For example, 4 buttons after a knob make one column next to the knob. There is no vertical space between stacked elements.

---

## Pages

Use pages to put many elements on a small panel. The panel shows one page at a time.

- **Change the page:** click a page button in the header, or set **Current Page**.
- **Add a page:** turn on Edit Mode and click **+** in the header, or set a higher number in **Num Pages**.
- **Delete a page:** turn on Edit Mode, right-click the page button, then click **Destroy Page**.

> **CAUTION:** When you delete a page, all its elements and their parameters are also deleted. The pages after it move down by one number.

> **NOTE:** The page buttons count from **1**. The **Current Page** parameter, the **PARAMS** pages and the **Page** field in the editor count from **0**. Page button 1 is page `0`.

The builder adds new elements to the current page. The parameters of each page are on their own parameter page on the component: **PARAMS 0**, **PARAMS 1**, and so on.

---

## Save and load a layout

Your elements are part of the component. When you save your project, they are saved too.

You can also save a layout to a Text DAT. Use this to keep a backup, or to use the same layout in another SIMPLE_UI component.

### Save a layout

On page **COMMON**, pulse **Save Current Layout**.

SIMPLE_UI then:

- makes a new Text DAT next to the component, named `simpleUILayout`
- copies the layout to the clipboard.

A layout contains the elements: their page, order, type, parameter name, label, range, default value and options. It does **not** contain:

- the current values of the parameters, and the colors of color pickers
- the CHOPs and TOPs in the viewers
- MIDI mappings
- **Num Pages** and the settings on page **STYLE**

### Load a layout

1. Put the layout Text DAT in the **Config DAT** parameter.
2. Pulse **Load From Config DAT**.
3. In the box that opens, click **Load**. To [save the current layout](#save-a-layout) first, click **Save and Load**.
4. If the layout has more pages than the panel, set **Num Pages** to the correct number.

> **CAUTION:** Loading a layout replaces all elements on the panel. Parameters that are not in the new layout are deleted, with their MIDI mappings.

If a parameter in the new layout has the same name, type and page as an old one, SIMPLE_UI keeps its current value.

### Clear the layout

1. Pulse **Clear Current Layout**.
2. In the box that opens, click **Clear**. To [save the layout](#save-a-layout) first, click **Save Before Clearing**.

> **CAUTION:** This removes all elements, their parameters and their MIDI mappings.

### Write a layout by hand

The layout is a JSON list. Each item is one element. You can write or edit a layout by hand, then load it.

```json
[
 {"page": 0, "type": "slider", "name": "Gain", "label": "gain", "rangeMin": 0.0, "rangeMax": 1.0, "default": 0.5},
 {"page": 0, "type": "menu", "name": "Mode", "label": "mode", "menuOptions": "a b c", "select": "a"},
 {"page": 1, "type": "colorpicker", "name": "Tint", "label": "tint"}
]
```

| Key | Used by | Meaning |
|---|---|---|
| `page` | all | Page number. The first page is `0`. |
| `type` | all | Element type (see [Element types](#element-types)). Use the exact name, in lowercase. An item with an unknown type is skipped. |
| `name` | all | Parameter name. The rules for [parameter names](#tips) apply. |
| `label` | all | Text shown on the element. Spaces are allowed. |
| `rangeMin`, `rangeMax` | `slider`, `slider-vertical`, `knob`, `meter`, `stepper`, `chop-viewer` | Lowest and highest value. |
| `default` | `slider`, `slider-vertical`, `knob`, `meter`, `stepper`, `toggle`, `string` | Default value. |
| `menuOptions` | `menu`, `radio-buttons` | Options, with spaces between them. Patterns are allowed. |
| `select` | `menu`, `radio-buttons` | Default option. |

Elements on the same page are placed in the order of the list.

---

## MIDI mapping

You can control elements with a MIDI controller, or with any CHOP.

### Prepare

1. On page **COMMON**, put a CHOP in **MIDI CHOP**. Each channel of the CHOP can control elements. Any CHOP works, for example a MIDI In CHOP.
2. Set **Midi Input Range** to the value range of the CHOP: `zero to one` or `zero to 127`.

### Make a mapping

1. Turn on **Midi Map**, or push **Ctrl + Shift + M** while the panel has focus. The panel gets a green edge.
2. Click the element that you want to control. An outline shows that it is ready. To cancel, click it again.
   - For `menu` and `radio-buttons`, click one option. Each option has its own mapping. Open a `menu` first to see its options.
   - For `colorpicker`, click the red, green or blue field. Each field has its own mapping. This works only when **Color Picker Input Mode** is `rgb` or `rgb255`.
3. Move the control on your MIDI controller (or change the CHOP channel).
4. Do steps 2 and 3 again for other elements.
5. Turn off **Midi Map**.

The mappings stay active after you turn off Midi Map.

If you map an element again, the new mapping replaces the old one. One MIDI control can control more than one element.

To see a mapping, turn on **Midi Map** and hold the mouse over the element. A small label shows the name of the channel.

### Remove mappings

- To remove the mapping of one element: turn on **Midi Map**, then right-click the element. For a menu option or a color field, right-click that option or field.
- To remove all mappings: pulse **Remove All Midi Mappings**, then click **Remove All**.

### How each type reacts to MIDI

| Type | Reaction |
|---|---|
| `slider`, `slider-vertical`, `knob`, `meter`, `stepper` | Follows the control. The control range is scaled to the range of the element. |
| `toggle` | If **Toggle With Midi** is on: each push of the control switches the toggle. If it is off: the toggle is on while the control is pushed. |
| `button` | Is on while the control is pushed. |
| `menu`, `radio-buttons` | Selects the mapped option when the control is pushed. |
| `colorpicker` | Each mapped field (red, green or blue) follows its control. |

"Pushed" means that the value goes above half of the input range.
dealing with cc mapping for buttons is on the horizon.

`string`, `divider`, `chop-viewer` and `top-viewer` do not react to MIDI.

---

## Colors

1. On page **STYLE**, pulse **Open Color Editor**. A parameter window opens.
2. Select a **Color Theme**:
   - `bright` – a fixed light theme.
   - `customcolors` – your own colors. This is the default, and it starts as a dark theme.
   - and a few more now
   
1. To change the colors, select `customcolors`.

| Color | What it changes |
|---|---|
| font-label | The labels of the elements and the page buttons. |
| font | The values: numbers, text and menu options. Also the **[edit]** and **[add]** buttons. |
| font-faded | Placeholder text, the open/close arrows, the background of text fields and the body of knobs. |
| highlight | Selected text, and the **APPEND** button. |
| slider-track | The filled part of sliders, knobs and meters. Also used in toggles and the CHOP viewer. |
| accent | A second color in buttons, toggles, sliders and knobs. |
| linework | The lines and outlines. |
| bg0, bg1 | The two colors of the background gradient. |

The alpha of `bg0` and `bg1` sets how transparent the background is.

**bg Gradient Style** sets the shape of the background gradient.

---

## Parameter reference

### STYLE page

| Parameter | Description |
|---|---|
| Header Label | The text shown in the header of the panel. |
| Font File | The font (Share Tech Mono). It is read-only. |
| font size | The text size. |
| Width | The width of the panel, in pixels. |
| Standard Element Width | The width of a full-width element, in pixels. It is read-only. SIMPLE_UI calculates it from Width and Horizontal Spacing. |
| Row Height | The height of one row, in pixels. |
| Vertical Spacing | The space between rows, in pixels. |
| Horizontal Spacing | The space at the left and right sides, and between elements in the same row, in pixels. |
| Stack Elements | When on, elements also fill the empty space below shorter elements in the same row (see [How elements are placed](#how-elements-are-placed)). On by default. |
| Open Color Editor | Opens the color settings (see [Colors](#colors)). |
| Color Picker Input Mode | What the fields of color pickers show (see [Color picker](#color-picker)). |
| Max Menu Options (before scroll) | How many options an open `menu` shows. If there are more, the list scrolls. The minimum is 3. |
| Knob Sensitivity | How fast knobs turn when you drag. A higher number is faster. |

The height of the panel is set automatically, from the elements on the current page.

### COMMON page

| Parameter | Description |
|---|---|
| Config DAT | The Text DAT to load a layout from (see [Load a layout](#load-a-layout)). |
| Load From Config DAT | Loads the layout from Config DAT. |
| Save Current Layout | Saves the layout to a new Text DAT (see [Save a layout](#save-a-layout)). |
| Clear Current Layout | Removes all elements (see [Clear the layout](#clear-the-layout)). |
| Edit Mode | Turns Edit Mode on or off (see [Edit Mode](#edit-mode)). |
| Show Edit Mode On UI | Shows or hides the **[edit]** and **[add]** buttons on the panel. |
| Expanded | When off, the panel shows only the header. You can also click the arrow in the header. |
| Current Page | The page that is shown. The first page is `0`. |
| Num Pages | The number of pages. The minimum is 1. |
| Midi Map | Turns MIDI mapping mode on or off (see [MIDI mapping](#midi-mapping)). |
| MIDI CHOP | The CHOP that controls the mapped elements. |
| Toggle With Midi | Sets how toggles react to MIDI (see [How each type reacts to MIDI](#how-each-type-reacts-to-midi)). |
| Midi Input Range | The value range of the MIDI CHOP. |
| Remove All Midi Mappings | Removes all MIDI mappings. |

### PARAMS pages

These pages hold one parameter for each element. SIMPLE_UI makes and removes them for you. Do not add or delete parameters on these pages by hand. Use the builder and Edit Mode, or edit the JSON.

### (dev) page

Settings for developing SIMPLE_UI itself. You do not need them to use the component. Just some quality of life for me.

---

## Keyboard shortcuts

The panel must have focus. Click the panel first. On macOS, use **cmd** instead of **Ctrl**.

| Keys | Action |
|---|---|
| Ctrl + Shift + E | Turns Edit Mode on or off. |
| Ctrl + Shift + M | Turns Midi Map on or off. |
| Ctrl + Shift + B | Opens the builder. |
| Enter (in the builder) | Adds the element. |
