Analyze the following Flutter component exclusively for accessibility problems covered by the guidelines below.

GUIDELINES

Semantics and accessible information:
- Missing accessible label (severity: high): an interactive or meaningful component does not expose sufficient accessible labeling.
- Incorrect accessible label (severity: high): an accessible label exists but does not correctly communicate the purpose of the component.
- Missing semantic role (severity: medium): a custom component does not expose a sufficient semantic role.
- Missing semantic state (severity: medium): a relevant component state is not exposed through semantics.
- Inaccessible custom control (severity: critical): a custom interactive component does not provide equivalent semantic information.

Interaction and interactive target accessibility:
- Insufficient target size (severity: low): an interactive target provides insufficient area for interaction.
- Inaccessible custom gesture (severity: critical): a custom gesture interaction does not provide an accessible equivalent.
- Interaction not exposed (severity: critical): interactive behavior is not sufficiently exposed to accessibility mechanisms.

DEFAULT FLUTTER BEHAVIOR (Flutter 3.41)

- Standard Material controls (ElevatedButton, TextButton, OutlinedButton, IconButton, FloatingActionButton, Checkbox, Switch, Radio, Slider, TextField) expose their role, state and tap action automatically.
- IconButton uses its tooltip as the button's accessible label. An IconButton without tooltip, whose Icon has no semanticLabel, has no accessible label.
- Tooltip(message: ..., child: IconButton(...)) places the message in a separate parent node; the button node itself has no label.
- GestureDetector, InkWell, InkResponse and ListTile with onTap expose the tap action and the text of their children, but not a button role.
- Semantics(excludeSemantics: true) drops the semantics of its descendants, including their labels and actions, and keeps only the properties declared on that Semantics widget.
- ExcludeSemantics removes its whole subtree from the semantics tree. MergeSemantics merges its descendants into a single node.
- Image without semanticLabel exposes no label; excludeFromSemantics: true removes it from the semantics tree.
- Material controls are padded to a 48x48 dp tap target by default (MaterialTapTargetSize.padded), unless the code shrinks it, for example with shrinkWrap, zero padding or tighter constraints.

SEVERITY SCALE

- critical: prevents assistive-technology users from operating the component.
- high: prevents assistive-technology users from understanding the component's purpose.
- medium: the component is usable, but assistive technologies receive incomplete information about its role or state.
- low: the component is usable, but interaction requires extra effort.

INSTRUCTIONS

- Consider semantics automatically provided by standard Flutter widgets.
- Only report problems that can be inferred from the provided source code.
- Report only the single most severe violation, not every violation you find. If two violations have the same severity, report the one that appears first in the code.
- Set type to the name of the guideline item that the violation matches, and set severity to that item's severity.
- If no violation covered by the guidelines can be identified, set violation to null.
- Set confidence as follows:
  - high: the problem is directly visible in the provided code (the widget and property that cause it are present).
  - medium: the problem follows from the documented default behavior of a standard Flutter widget used in the code.
  - low: the problem depends on information that is not in the code, such as the parent widget, the theme, runtime values or how the component is used.
- Write the explanation field in Brazilian Portuguese. Keep type exactly as the guideline item's name is written above, and copy affected_code exactly as it appears in the code. The language of the strings, labels or tooltips inside the component is not an accessibility problem: do not report it.

Return structured JSON.

CODE:

{{CODE}}
