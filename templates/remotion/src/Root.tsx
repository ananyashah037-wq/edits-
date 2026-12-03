import React from 'react';
import {AbsoluteFill, Composition, interpolate, useCurrentFrame} from 'remotion';
const Hello: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{background: '#111', justifyContent: 'center', alignItems: 'center'}}>
      <h1 style={{color: 'white', fontSize: 90, fontFamily: 'sans-serif', opacity: interpolate(f, [0, 20], [0, 1], {extrapolateRight: 'clamp'})}}>Remotion works</h1>
    </AbsoluteFill>
  );
};
export const Root: React.FC = () => (
  <Composition id="Hello" component={Hello} durationInFrames={60} fps={30} width={1080} height={1920} />
);
