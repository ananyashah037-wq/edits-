import React from 'react';
import {AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';

export const Title: React.FC<{text: string; sub: string}> = ({text, sub}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const pop = spring({frame, fps, config: {damping: 12}});
  const subIn = interpolate(frame, [15, 30], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{background: 'linear-gradient(160deg,#7c3aed,#f59e0b)', justifyContent: 'center', alignItems: 'center', fontFamily: 'DejaVu Sans, sans-serif'}}>
      <div style={{transform: `scale(${pop})`, fontSize: 110, fontWeight: 900, color: 'white', textAlign: 'center', padding: 60, textShadow: '0 8px 30px rgba(0,0,0,.35)'}}>{text}</div>
      <div style={{opacity: subIn, transform: `translateY(${(1 - subIn) * 40}px)`, fontSize: 64, color: '#111', background: 'white', borderRadius: 999, padding: '16px 48px', fontWeight: 700}}>{sub}</div>
    </AbsoluteFill>
  );
};
