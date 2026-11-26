---
name: frontend-a11y
description: Build or review accessible React and Next.js forms and interactive components with semantic controls, keyboard behavior and focus management.
license: MIT
---

# Frontend accessibility

Start with native elements or the project's accessible component library.
Review the real interaction and its states, then choose the applicable checks.

- **Forms:** Associate visible labels and instructions with controls. Connect
  field errors using stable IDs and `aria-describedby`, mark invalid fields,
  and focus the first invalid control after failed submission when useful.
  Announce dynamic outcomes without duplicating announcements.
- **Controls and structure:** Use buttons for actions, anchors for navigation
  and landmarks and headings for page structure. Name icon-only controls.
  Give meaningful images alternative text and decorative images empty alt.
- **Compound widgets:** Support the widget's expected keyboard model, visible
  focus and current or selected state. A custom combobox needs an accessible
  name, expanded state and active option semantics. Use the library's focus and
  pointer handling so option selection does not reopen the menu.
- **Dialogs:** Move focus to a sensible target, keep modal focus contained,
  make the background inert and restore focus to the opener when appropriate.
- **Motion and dynamic states:** Honor reduced-motion preferences. Verify
  loading, error and success feedback during the actual flow.

Exercise the affected flow by keyboard, including reverse tab order, Escape
and focus restoration where applicable. Check rendered focus and responsive
behavior. Use available accessibility inspection and report which states and
assistive technologies were actually tested. For review requests, report
findings with locations and fixes within the requested scope.

Adapted from ECC Frontend Accessibility Patterns. See the [MIT notice](LICENSE).
