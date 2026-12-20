# Motion field guide

Choose one effect for a specific user action or story beat. For repeated controls start around 120–200 ms, allow interruption and prioritize immediate feedback. For an occasional scene change prototype a short transition, then compare it with a direct cut. Prefer CSS transforms and opacity, then Web Animations for reversible sequences. Use canvas or WebGL only when the scene demands it.

Start with semantic content, keyboard and touch. Respect reduced motion with a static equivalent, provide pause for ongoing movement, stop work offscreen and never block reading on animation. Check a real phone-sized view, keyboard focus, rapid reversal, slow loading, layout shift and frame time. Remove an effect when the plain version communicates better.

| Effect | Use when you need to | Implementation and fallback |
|---|---|---|
| Video text mask | Short title with texture | Clip muted inline video inside large type. Keep selectable text and a high-contrast poster. |
| 3D scroll character | Explain a process | Map normalized scroll to authored poses. Offer still frames and a skip link. |
| Image stack intro | Introduce a series | Stagger transforms from one reserved ratio. Load the front image first and allow immediate entry. |
| Elastic text | Brief tactile emphasis | Spring a visual copy back once. Keep reading order and layout fixed. |
| Particle dispersion | Scene exit | Sample a low-resolution alpha mask once. Limit particle lifespan and substitute a fade. |
| Hover index | Choose a project | Key a single preview to focused links. On touch use visible thumbnails without intercepting navigation. |
| 3D object trail | Playful canvas | Reuse a small mesh pool. Drop old instances and disable on coarse pointers. |
| X-ray hover | Reveal underlying construction | Move a clipped second layer. Add a persistent show-both control. |
| Rolodex carousel | Browse ordered items | Rotate cards around a shared edge. Inert hidden panels and add previous and next buttons. |
| Pixel storm | Change chapters | Animate a seeded tile grid on one canvas. Reveal content immediately if slow. |
| 3D tilt | Inspect a cover | Clamp rotation to a few degrees and reset on leave. Keep the hit target flat. |
| Number pop-in | Announce a verified result | Reserve tabular width. Expose the final value once to assistive tech. |
| Text state swaps | Reflect an action | Crossfade equal-width labels. Preserve an accessible action name and report actual state. |
| Confetti burst | Celebrate a milestone | Fire once on confirmed completion. Stop quickly and leave the success message visible. |
| Gooey plus reveal | Expand related actions | Blend decorative circles with a bounded SVG filter. Expose a real expanded button. |
| Icon swap | Show a toggle | Use matched view boxes. Synchronize pressed state and keep a visible label. |
| Success check | Confirm persistence | Draw a short SVG stroke after acknowledgement. Test rejection and delayed responses. |
| Avatar group hover | Identify collaborators | Spread a tight group on focus. Provide a plain list with names on tap. |
| Card stack hover | Preview depth | Offset only decorative cards. Provide an explicit browse action and avoid covered links. |
| Error state shake | Highlight invalid input | Use a single small translation. Focus the issue and associate a persistent explanation. |
| Input clear with dissolve | Confirm reset | Clear the real value immediately. Fade an empty overlay without copying sensitive values. |
| Skeleton loader and reveal | Real delayed content | Reserve final geometry. Set busy state and offer errors and retry on failure. |
| Text reveal | Establish reading rhythm | Clip line groups without splitting accessible words. Default to visible if scripts fail. |
| Shimmer text | Momentary highlight | Sweep once through a bounded gradient. Maintain contrast across the sweep. |
| Organic shimmer | Suggest changing material | Animate a small noise texture briefly. Freeze when offscreen or idle. |
| Dropdown menu morph | Related menus | Interpolate a shared background between measured bounds. Support Escape and focus return. |
| Toast open/close | Transient confirmation | Use a status region, dismiss control and pause on focus. Retain important errors inline. |
| Like button | Express a preference | Bind the count to one pending mutation. Reverse a rejected optimistic update. |
| Learn more hover | Signal navigation | Move an arrow on focus and hover. Keep destination text visible and stable. |
| Checkbox check | Confirm selection | Animate the mark on a native input. Test Space, mixed state and forced colors. |
| Exploded view | Show assembly | Separate parts along labeled axes with a range control. Supply a numbered diagram. |
| Before/after hero | Compare real changes | Align image crops behind a labeled slider. Offer separate views and arrow keys. |
| Liquid distortion | Explore a surface | Limit displacement to an image layer. Keep type outside and use an undistorted fallback. |
| Venom button | Organic adhesion | Stretch a pseudo-element toward the pointer. Keep the button stationary and fully tappable. |
| Spiral gallery | Explore a sequence | Place images along a spiral using transforms. Preserve a linear list and direct selection. |
| Particle portrait | Introduce a subject | Sample an approved portrait at low density. Keep the original image and alt text as fallback. |
| Image accordion | Select a story | Expand a panel on activation. Keep headers visible and use a vertical stack on phones. |
| ASCII animation | Show tonal motion | Map small grayscale frames to a fixed-width glyph ramp. Hide decorative text from screen readers. |
| 3D parallax | Separate scene layers | Move two or three planes at bounded ratios. Disable depth during reduced motion and zoom. |
| Dither explosion | Pixelated transition | Threshold a fixed noise map into clusters. Avoid full-field flashing and allow an instant cut. |
| Galaxy hover reveal | Reveal a hidden scene | Expose a star texture through a radial mask. Include a static reveal button. |
| Sky tear | Connect two scenes | Animate a jagged SVG clip path. Keep foreground controls independent and provide a cut. |
| Heat map | Show activity | Draw weighted cells with a labeled scale and a table. Use synthetic or approved aggregated data only. |
| ASCII reveal | Decode a headline | Resolve a decorative overlay toward the actual text. Leave the semantic heading intact. |
| Eyes that follow you | Character feedback | Bound pupil vectors to each eye. Recenter on blur and avoid camera or gaze tracking. |
| Video ribbon | Show adjacent moments | Crop one muted clip into a strip. Pause offscreen and show posters on constrained devices. |
| Halftone hover | Expose image detail | Crossfade a prepared dot texture into the photograph. Match keyboard focus or tap. |
| Swimming pixel animals | Bring empty space to life | Step a tiny sprite atlas along bounded paths. Stop on pause and avoid covering controls. |
| Season swap | Compare themed scenes | Swap coordinated layers via an explicit selector. Preserve text contrast and current position. |
| Zoom into the screen | Enter a project | Scale a preview toward its bounds then hand off focus to the destination. Support back and skip. |

## Choose between similar treatments

| User need | Start with | Change course when | Proof to collect |
|---|---|---|---|
| Understand assembly | Exploded view with labeled parts and a reset | Depth obscures the join. Use stepped diagrams. | A user can identify the same part before separation and after reset. |
| Compare two states | Before/after with aligned landmarks and arrow controls | The subject moves between captures. Use paired images with captions. | Both states remain reachable by keyboard and on a narrow screen. |
| Explore a collection | Accordion with a persistent index | Keeping more than one project visible is important. Switch to a list. | Opening details and returning preserves scroll and focus. |
| Express personality | One bounded illustration reacting to a pointer | It obscures copy, competes with the main action or requires tracking. Use a static pose. | Touch and reduced-motion users receive the same information. |
| Mark a state change | A short icon swap paired with a status label | The request is pending or failed. Preserve a real pending or retry state. | Interrupt and retry without announcing success twice. |

Prototype one difficult transition on real content. Capture resting, intermediate and interrupted frames. Reverse it halfway, navigate away, return and resize. Profile the busiest frame on the target device. Compare dropped frames, input response and layout shift against a direct cut under the same conditions. Suspend hidden canvases and cancel stale animation callbacks. Preserve focus and semantic state independently of animation completion.
