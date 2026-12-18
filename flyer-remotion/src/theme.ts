import content from '../../content.json';

export const C = {
  bg: '#0b1220',
  card: '#121b2e',
  green: '#22c55e',
  ink: '#e8eef9',
  muted: '#8fa0b8',
  red: '#ff4d6a',
} as const;

export const FONT =
  'InterVar, system-ui, -apple-system, Segoe UI, Roboto, Arial, sans-serif';

// Prices, contact and promises come from content.json, the same file the
// HyperFrames cut reads. Change them there, not here.
export const BRAND = content.brand;
export const PHONE = content.contact.phone;
export const HOURS = content.contact.hours;
export const EMAIL = content.contact.email;
export const PROMISES = content.promises;
export const PRICES = content.prices;
