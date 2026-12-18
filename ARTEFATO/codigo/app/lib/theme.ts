import { DarkTheme, type Theme } from 'expo-router/react-navigation';

// Mesmos valores de global.css, para o que não aceita classe (SVG, navegação).
export const THEME = {
  background: '#0a0d10',
  foreground: '#f1f3f5',
  card: '#141a20',
  cardForeground: '#f1f3f5',
  popover: '#141a20',
  popoverForeground: '#f1f3f5',
  primary: '#ffb020',
  primaryForeground: '#181100',
  secondary: '#1b2229',
  secondaryForeground: '#f1f3f5',
  muted: '#1b2229',
  mutedForeground: '#a4adb6',
  accent: '#26313b',
  accentForeground: '#f1f3f5',
  destructive: '#ff6b6b',
  destructiveForeground: '#2a0606',
  success: '#4ccf8a',
  border: '#26313b',
  input: '#26313b',
  ring: '#ffb020',
};

export const NAV_THEME: Theme = {
  ...DarkTheme,
  colors: {
    background: THEME.background,
    border: THEME.border,
    card: THEME.card,
    notification: THEME.destructive,
    primary: THEME.primary,
    text: THEME.foreground,
  },
};
