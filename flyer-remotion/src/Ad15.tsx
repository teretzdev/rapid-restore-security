import React from 'react';
import {
  AbsoluteFill,
  Sequence,
  interpolate,
  spring,
  useCurrentFrame,
  useVideoConfig,
} from 'remotion';
import {
  BRAND,
  C,
  EMAIL,
  FONT,
  HOURS,
  PHONE,
  PRICES,
  PROMISES,
} from './theme';
import {sceneFrames, sceneStarts} from './timing';

/**
 * 15-second paid-ad cut. Five beats. The voice sets each beat's length (see
 * src/timing.ts). This is a separate, tighter film: it is not a speed-up of
 * the 32 s flyer.
 */
const FRAMES = sceneFrames('ad15');
const STARTS = sceneStarts('ad15');

const PAD_X = 84;
const PAD_Y = 120;

const HERO = 100;
const H2 = 74;
const LEAD = 46;
const SMALL = 30;

/** Fade and rise on a spring. Same feel as the long cut. */
const Rise: React.FC<{
  delay?: number;
  children: React.ReactNode;
  style?: React.CSSProperties;
}> = ({delay = 0, children, style}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const p = spring({
    frame: frame - delay,
    fps,
    config: {damping: 200, mass: 0.7, stiffness: 120},
  });
  return (
    <div
      style={{
        opacity: p,
        transform: `translateY(${(1 - p) * 28}px)`,
        ...style,
      }}
    >
      {children}
    </div>
  );
};

/** Scene shell: same margins and glow as the long cut. */
const Scene: React.FC<{
  children: React.ReactNode;
  align?: 'center' | 'left';
}> = ({children, align = 'center'}) => (
  <AbsoluteFill
    style={{
      background: C.bg,
      fontFamily: FONT,
      color: C.ink,
      padding: `${PAD_Y}px ${PAD_X}px`,
      display: 'flex',
      flexDirection: 'column',
      justifyContent: 'center',
      alignItems: align === 'center' ? 'center' : 'flex-start',
      textAlign: align,
      gap: 26,
    }}
  >
    <AbsoluteFill
      style={{
        background:
          'radial-gradient(ellipse 80% 50% at 50% 0%, rgba(34,197,94,0.16), transparent 70%)',
        pointerEvents: 'none',
      }}
    />
    {children}
  </AbsoluteFill>
);

/** Dip to the background between beats, so cuts do not feel harsh. */
const BeatFade: React.FC<{children: React.ReactNode; length: number}> = ({
  children,
  length,
}) => {
  const frame = useCurrentFrame();
  const opacity = interpolate(
    frame,
    [0, 3, length - 4, length],
    [0, 1, 1, 0],
    {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}
  );
  return <AbsoluteFill style={{opacity}}>{children}</AbsoluteFill>;
};

const Label: React.FC<{children: React.ReactNode; delay?: number}> = ({
  children,
  delay = 0,
}) => (
  <Rise delay={delay}>
    <div
      style={{
        fontSize: SMALL,
        fontWeight: 800,
        letterSpacing: '0.18em',
        color: C.green,
        textTransform: 'uppercase',
      }}
    >
      {children}
    </div>
  </Rise>
);

const Text: React.FC<{
  size: number;
  weight?: number;
  color?: string;
  children: React.ReactNode;
}> = ({size, weight = 500, color = C.ink, children}) => (
  <div style={{fontSize: size, lineHeight: 1.22, fontWeight: weight, color}}>
    {children}
  </div>
);

const Phone: React.FC<{size: number; delay?: number}> = ({size, delay = 0}) => (
  <Rise delay={delay} style={{width: '100%'}}>
    <div
      style={{
        fontSize: size,
        fontWeight: 800,
        letterSpacing: '-0.01em',
        color: C.green,
        fontVariantNumeric: 'tabular-nums',
        whiteSpace: 'nowrap',
        textAlign: 'center',
      }}
    >
      {PHONE}
    </div>
  </Rise>
);

const Beat1: React.FC = () => (
  <Scene>
    <Label delay={2}>{BRAND}</Label>
    <Rise delay={6}>
      <Text size={HERO} weight={900}>
        YOUR WEBSITE JUST GOT{' '}
        <span style={{color: C.green}}>HACKED.</span>
      </Text>
    </Rise>
    <Rise delay={22}>
      <Text size={H2} weight={700}>
        Now what?
      </Text>
    </Rise>
    <Phone size={84} delay={34} />
  </Scene>
);

const Beat2: React.FC = () => (
  <Scene align="left">
    <Label delay={2}>Do this first</Label>
    <Rise delay={8}>
      <Text size={H2} weight={800}>
        Do not delete files.
      </Text>
    </Rise>
    <Rise delay={16}>
      <Text size={H2} weight={800}>
        Do not reinstall.
      </Text>
    </Rise>
    <Rise delay={26}>
      <Text size={LEAD} weight={600} color={C.green}>
        Call me first.
      </Text>
    </Rise>
    <Rise delay={34}>
      <Text size={LEAD} weight={500} color={C.muted}>
        You could erase the evidence.
      </Text>
    </Rise>
  </Scene>
);

const Beat3: React.FC = () => (
  <Scene align="left">
    <Label delay={2}>What I do</Label>
    <Rise delay={8}>
      <Text size={H2} weight={700}>
        I clean it, close the hole, and send a written report.
      </Text>
    </Rise>
    <Rise delay={26}>
      <Text size={HERO * 0.9} weight={900} color={C.green}>
        {PRICES.cleanup_flat}
      </Text>
    </Rise>
    <Rise delay={34}>
      <Text size={LEAD} weight={500} color={C.muted}>
        for a standard site
      </Text>
    </Rise>
  </Scene>
);

const Beat4: React.FC = () => (
  <Scene align="left">
    <Label delay={2}>How fast</Label>
    <Rise delay={8}>
      <Text size={H2} weight={800}>
        {PROMISES.start}
      </Text>
    </Rise>
    <Rise delay={24}>
      <Text size={LEAD} weight={500} color={C.muted}>
        St. Louis local. Remote by default.
      </Text>
    </Rise>
    <Rise delay={34}>
      <Text size={LEAD} weight={600} color={C.green}>
        {PROMISES.flat_prices}
      </Text>
    </Rise>
  </Scene>
);

const Beat5: React.FC = () => (
  <Scene>
    <Label delay={2}>Call or text now</Label>
    <Phone size={HERO * 0.92} delay={8} />
    <Rise delay={16}>
      <Text size={LEAD} weight={600}>
        {HOURS}
      </Text>
    </Rise>
    <Rise delay={24}>
      <Text size={LEAD} weight={600} color={C.green}>
        {PROMISES.new_jobs}
      </Text>
    </Rise>
    <Rise delay={32}>
      <Text size={LEAD} weight={500} color={C.muted}>
        {EMAIL}
      </Text>
    </Rise>
    <Rise delay={40}>
      <Text size={SMALL + 2} weight={600} color={C.muted}>
        {BRAND}
      </Text>
    </Rise>
  </Scene>
);

export const Ad15: React.FC = () => {
  const beats = [Beat1, Beat2, Beat3, Beat4, Beat5];
  return (
    <AbsoluteFill style={{background: C.bg}}>
      {beats.map((Beat, i) => (
        <Sequence key={i} from={STARTS[i]} durationInFrames={FRAMES[i]}>
          <BeatFade length={FRAMES[i]}>
            <Beat />
          </BeatFade>
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};
