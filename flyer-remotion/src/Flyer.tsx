import React from 'react';
import {
  AbsoluteFill,
  Sequence,
  interpolate,
  spring,
  useCurrentFrame,
  useVideoConfig,
} from 'remotion';
import {C, EMAIL, FONT, HOURS, PHONE} from './theme';

export type Variant = 'vertical' | 'square';
export type FlyerProps = {
  variant: Variant;
};

/**
 * Scene lengths in frames. Both variants share the same lengths, so one
 * voice track and one caption sheet fit both cuts.
 */
const TIMELINE: Record<Variant, number[]> = {
  // Both cuts share these lengths, so one voice track and one caption sheet
  // fit both. The signs scene is 4.33 s and the end card 3 s.
  vertical: [110, 120, 130, 90, 140, 130, 70, 80, 90],
  square: [110, 120, 130, 90, 140, 130, 70, 80, 90],
};

type Layout = {
  padX: number;
  padY: number;
  hero: number;
  h2: number;
  lead: number;
  row: number;
  small: number;
  price: number;
  gap: number;
};

const LAYOUT: Record<Variant, Layout> = {
  vertical: {
    padX: 84,
    padY: 120,
    hero: 100,
    h2: 74,
    lead: 46,
    row: 40,
    small: 30,
    price: 52,
    gap: 26,
  },
  square: {
    padX: 72,
    padY: 76,
    hero: 80,
    h2: 56,
    lead: 34,
    row: 31,
    small: 25,
    price: 38,
    gap: 16,
  },
};

type L = Layout;

const num = (n: number) => String(n).padStart(2, '0');

/** Fade and rise, driven by a spring. No animation library. */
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

/** Scene shell: centred column, brand glow, consistent padding. */
const Scene: React.FC<{
  l: L;
  children: React.ReactNode;
  align?: 'center' | 'left';
}> = ({l, children, align = 'center'}) => (
  <AbsoluteFill
    style={{
      background: C.bg,
      fontFamily: FONT,
      color: C.ink,
      padding: `${l.padY}px ${l.padX}px`,
      display: 'flex',
      flexDirection: 'column',
      justifyContent: 'center',
      alignItems: align === 'center' ? 'center' : 'flex-start',
      textAlign: align,
      gap: l.gap,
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

const Label: React.FC<{l: L; children: React.ReactNode; delay?: number}> = ({
  l,
  children,
  delay = 0,
}) => (
  <Rise delay={delay}>
    <div
      style={{
        fontSize: l.small,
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

const Body: React.FC<{
  l: L;
  size: number;
  weight?: number;
  color?: string;
  children: React.ReactNode;
}> = ({l, size, weight = 500, color = C.ink, children}) => (
  <div style={{fontSize: size, lineHeight: 1.25, fontWeight: weight, color}}>
    {children}
  </div>
);

const Phone: React.FC<{l: L; size: number; delay?: number}> = ({
  l,
  size,
  delay = 0,
}) => (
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

/** Numbered list row on a card. */
const Row: React.FC<{
  l: L;
  index: number;
  title: string;
  detail?: string;
  delay: number;
  accent?: string;
}> = ({l, index, title, detail, delay, accent = C.green}) => (
  <Rise delay={delay} style={{width: '100%'}}>
    <div
      style={{
        display: 'flex',
        alignItems: 'flex-start',
        gap: 18,
        background: C.card,
        border: `1px solid rgba(232,238,249,0.08)`,
        borderLeft: `4px solid ${accent}`,
        borderRadius: 14,
        padding: l.row > 34 ? '20px 22px' : '14px 16px',
        width: '100%',
      }}
    >
      <div
        style={{
          fontSize: l.row * 0.8,
          fontWeight: 800,
          color: accent,
          fontVariantNumeric: 'tabular-nums',
          minWidth: l.row * 1.25,
        }}
      >
        {num(index)}
      </div>
      <div style={{display: 'flex', flexDirection: 'column', gap: 4}}>
        <div style={{fontSize: l.row, fontWeight: 700, lineHeight: 1.2}}>
          {title}
        </div>
        {detail ? (
          <div style={{fontSize: l.small + 2, color: C.muted, lineHeight: 1.3}}>
            {detail}
          </div>
        ) : null}
      </div>
    </div>
  </Rise>
);

/** Price row: service on the left, price on the right. */
const PriceRow: React.FC<{
  l: L;
  label: string;
  price: string;
  delay: number;
}> = ({l, label, price, delay}) => {
  const long = label.length > 24;
  return (
    <Rise delay={delay} style={{width: '100%'}}>
      <div
        style={{
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
          gap: 14,
          paddingTop: 12,
          paddingBottom: 12,
          borderBottom: '1px solid rgba(232,238,249,0.12)',
        }}
      >
        <div
          style={{
            fontSize: long ? l.row * 0.86 : l.row,
            fontWeight: 600,
            lineHeight: 1.15,
            flex: 1,
          }}
        >
          {label}
        </div>
        <div
          style={{
            fontSize: long ? l.price * 0.8 : l.price,
            fontWeight: 800,
            color: C.green,
            whiteSpace: 'nowrap',
            fontVariantNumeric: 'tabular-nums',
            textAlign: 'right',
          }}
        >
          {price}
        </div>
      </div>
    </Rise>
  );
};

const Hook: React.FC<{l: L}> = ({l}) => (
  <Scene l={l}>
    <Label l={l} delay={2}>
      Rapid Restore Security
    </Label>
    <Rise delay={8}>
      <Body l={l} size={l.hero} weight={900}>
        YOUR WEBSITE JUST GOT HACKED.
      </Body>
    </Rise>
    <Rise delay={18}>
      <Body l={l} size={l.h2} weight={700} color={C.green}>
        Now what?
      </Body>
    </Rise>
    <Phone l={l} size={l.price * 1.5} delay={30} />
    <Rise delay={38}>
      <Body l={l} size={l.lead} weight={500} color={C.ink}>
        Call or text. {HOURS}
      </Body>
    </Rise>
    <Rise delay={48}>
      <Body l={l} size={l.small} weight={500} color={C.muted}>
        Jason James, St. Louis
      </Body>
    </Rise>
  </Scene>
);

const Cost: React.FC<{l: L; compact: boolean}> = ({l, compact}) => {
  const lines = [
    'A Chrome warning turns paying visitors away.',
    'Google can drop your site. Sales stop.',
    'Your host or card processor may send a warning.',
    'Even on a Friday night, you can ask for help.',
  ].filter((line) =>
    !compact || line !== 'Your host or card processor may send a warning.'
  );
  return (
    <Scene l={l} align="left">
      <Label l={l} delay={2}>
        What a hack costs you
      </Label>
      <div style={{display: 'flex', flexDirection: 'column', gap: l.gap, width: '100%'}}>
        {lines.map((line, i) => (
          <Rise key={line} delay={10 + i * 9} style={{width: '100%'}}>
            <div
              style={{
                fontSize: l.h2,
                fontWeight: 700,
                lineHeight: 1.2,
                color: i === lines.length - 1 ? C.green : C.ink,
              }}
            >
              {line}
            </div>
          </Rise>
        ))}
      </div>
    </Scene>
  );
};

const Signs: React.FC<{l: L}> = ({l}) => {
  const signs = [
    'Warning page replaces your site',
    'Redirects to spam or gambling',
    'Unknown admin accounts',
    'Files you never uploaded',
    'Unauthorized customer charges',
    'Alert from Google, host or processor',
  ];
  return (
    <Scene l={l} align="left">
      <Label l={l} delay={2}>
        Is your site hacked? Check these 6 signs
      </Label>
      <div style={{display: 'flex', flexDirection: 'column', gap: l.gap, width: '100%'}}>
        {signs.map((sign, i) => (
          <Row key={sign} l={l} index={i + 1} title={sign} delay={10 + i * 7} />
        ))}
      </div>
    </Scene>
  );
};

const DoThisFirst: React.FC<{l: L}> = ({l}) => (
  <Scene l={l}>
    <Label l={l} delay={2}>
      Do this first
    </Label>
    <Rise delay={10}>
      <Body l={l} size={l.hero * 0.72} weight={900} color={C.red}>
        DO NOT DELETE FILES OR REINSTALL.
      </Body>
    </Rise>
    <Rise delay={22}>
      <Body l={l} size={l.lead} weight={500}>
        You could erase evidence and make recovery harder. Call me first.
      </Body>
    </Rise>
    <Phone l={l} size={l.price * 1.3} delay={32} />
  </Scene>
);

const Steps: React.FC<{l: L}> = ({l}) => (
  <Scene l={l} align="left">
    <Label l={l} delay={2}>
      Three steps. You are not alone.
    </Label>
    <div style={{display: 'flex', flexDirection: 'column', gap: l.gap, width: '100%'}}>
      <Row
        l={l}
        index={1}
        title="Call or message"
        detail="Flat quote, usually same day."
        delay={10}
      />
      <Row
        l={l}
        index={2}
        title="Sign a short agreement"
        detail="I start within two business days."
        delay={22}
      />
      <Row
        l={l}
        index={3}
        title="I clean the site and close the gap"
        detail="Then a written report."
        delay={34}
      />
    </div>
  </Scene>
);

const Prices: React.FC<{l: L}> = ({l}) => (
  <Scene l={l} align="left">
    <Label l={l} delay={2}>
      Flat prices. No surprise bills.
    </Label>
    <div style={{width: '100%'}}>
      <PriceRow l={l} label="WordPress and store platforms" price="$500 flat" delay={10} />
      <PriceRow l={l} label="Custom PHP and MySQL" price="from $750" delay={18} />
      <PriceRow l={l} label="Web servers, first server" price="from $750" delay={26} />
      <PriceRow l={l} label="Forensics report" price="$250" delay={34} />
      <PriceRow
        l={l}
        label="Office computers, first machine"
        price="from $150"
        delay={42}
      />
    </div>
    <Rise delay={52}>
      <Body l={l} size={l.small} weight={500} color={C.muted}>
        Extra sites, servers and computers cost less. Ransomware triage from
        $400. On-site visit +$150. After-hours or weekend rush +$150.
      </Body>
    </Rise>
  </Scene>
);

const Trust: React.FC<{l: L}> = ({l}) => (
  <Scene l={l} align="left">
    <Label l={l} delay={2}>
      Why trust me
    </Label>
    <Rise delay={10}>
      <Body l={l} size={l.h2} weight={700}>
        About 20 years of web work. HTML since 1994. 60+ PHP projects.
      </Body>
    </Rise>
    <Rise delay={20}>
      <Body l={l} size={l.lead} weight={500} color={C.ink}>
        I cleaned and secured my own store after malware. I know what it is like
        as an owner.
      </Body>
    </Rise>
    <Rise delay={30}>
      <Body l={l} size={l.lead} weight={500} color={C.muted}>
        St. Louis local. Remote by default, on site when needed.
      </Body>
    </Rise>
  </Scene>
);

const Monitoring: React.FC<{l: L}> = ({l}) => (
  <Scene l={l} align="left">
    <Label l={l} delay={2}>
      Never get hacked twice
    </Label>
    <Rise delay={10}>
      <Body l={l} size={l.hero * 0.62} weight={900} color={C.green}>
        $100 per month per site
      </Body>
    </Rise>
    <Rise delay={20}>
      <Body l={l} size={l.lead} weight={500}>
        Daily malware checks. Weekly off-site backups. Monthly report.
      </Body>
    </Rise>
    <Rise delay={28}>
      <Body l={l} size={l.lead} weight={500}>
        Hacked on the plan? Cleanup included.
      </Body>
    </Rise>
    <Rise delay={36}>
      <Body l={l} size={l.small + 2} weight={500} color={C.muted}>
        Priority response: reply within 4 business hours, cleanup started within
        1 business day. Cancel anytime with 30 days notice.
      </Body>
    </Rise>
  </Scene>
);

const EndCard: React.FC<{l: L}> = ({l}) => (
  <Scene l={l}>
    <Label l={l} delay={2}>
      Call or text now
    </Label>
    <Rise delay={8}>
      <Body l={l} size={l.hero * 0.92} weight={900} color={C.green}>
        <span style={{whiteSpace: 'nowrap'}}>{PHONE}</span>
      </Body>
    </Rise>
    <Rise delay={16}>
      <Body l={l} size={l.lead} weight={600}>
        {HOURS}
      </Body>
    </Rise>
    <Rise delay={20}>
      <Body l={l} size={l.lead} weight={600} color={C.ink}>
        Taking new jobs now.
      </Body>
    </Rise>
    <Rise delay={24}>
      <Body l={l} size={l.lead} weight={500} color={C.muted}>
        {EMAIL}
      </Body>
    </Rise>
    <Rise delay={32}>
      <Body l={l} size={l.small} weight={700} color={C.ink}>
        Rapid Restore Security
      </Body>
    </Rise>
  </Scene>
);

/** Dip through the background between scenes, so cuts feel calm. */
const SceneFade: React.FC<{duration: number; children: React.ReactNode}> = ({
  duration,
  children,
}) => {
  const frame = useCurrentFrame();
  const opacity = interpolate(
    frame,
    [0, 6, Math.max(7, duration - 6), duration],
    [0, 1, 1, 0],
    {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}
  );
  return <AbsoluteFill style={{opacity}}>{children}</AbsoluteFill>;
};

export const Flyer: React.FC<FlyerProps> = ({variant}) => {
  const l = LAYOUT[variant];
  const compact = variant === 'square';
  const durations = TIMELINE[variant];
  let at = 0;
  const starts = durations.map((d) => {
    const from = at;
    at += d;
    return from;
  });

  const scenes = [
    <Hook l={l} key="hook" />,
    <Cost l={l} compact={compact} key="cost" />,
    <Signs l={l} key="signs" />,
    <DoThisFirst l={l} key="first" />,
    <Steps l={l} key="steps" />,
    <Prices l={l} key="prices" />,
    <Trust l={l} key="trust" />,
    <Monitoring l={l} key="monitoring" />,
    <EndCard l={l} key="end" />,
  ];

  return (
    <AbsoluteFill style={{background: C.bg}}>
      {scenes.map((scene, i) => (
        <Sequence
          key={i}
          from={starts[i]}
          durationInFrames={durations[i]}
          name={`scene-${i + 1}`}
        >
          <SceneFade duration={durations[i]}>{scene}</SceneFade>
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};
