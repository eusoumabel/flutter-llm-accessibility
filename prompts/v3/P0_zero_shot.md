You are analyzing the accessibility of a Flutter component.

Analyze the following Flutter code and identify accessibility problems that can be inferred from the provided code.

Report only the single most severe problem, not every problem you find. If two problems have the same severity, report the one that appears first in the code.

For the reported problem return:
- type
- affected_code
- explanation
- confidence
- severity (critical, high, medium or low)

If no accessibility problem can be identified, set violation to null.

Do not modify the code.
Do not assume information that is not available.

Set confidence as follows:
- high: the problem is directly visible in the provided code (the widget and property that cause it are present).
- medium: the problem follows from the documented default behavior of a standard Flutter widget used in the code.
- low: the problem depends on information that is not in the code, such as the parent widget, the theme, runtime values or how the component is used.

Write the type and explanation fields in Brazilian Portuguese. Copy affected_code exactly as it appears in the code. The language of the strings, labels or tooltips inside the component is not an accessibility problem: do not report it.

CODE:

{{CODE}}
