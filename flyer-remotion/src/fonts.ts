import {continueRender, delayRender, staticFile} from 'remotion';

/**
 * The render box has no system fonts, so the video ships Inter and waits for
 * it before the first frame. Chrome's default font stack would otherwise draw
 * nothing at all.
 */
export const FONT_FAMILY = 'InterVar';

if (typeof document !== 'undefined') {
  const handle = delayRender('Loading Inter');
  const face = new FontFace(
    FONT_FAMILY,
    `url(${staticFile('fonts/inter-var.woff2')}) format('woff2')`,
    {weight: '100 900', style: 'normal'}
  );
  document.fonts.add(face);
  face
    .load()
    .then(() => continueRender(handle))
    .catch(() => continueRender(handle));
}
