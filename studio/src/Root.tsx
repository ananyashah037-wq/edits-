import React from 'react';
import {Composition} from 'remotion';
import {Title} from './Title';

export const Root: React.FC = () => (
  <Composition
    id="Title"
    component={Title}
    durationInFrames={90}
    fps={30}
    width={1080}
    height={1920}
    defaultProps={{text: 'My new editing setup', sub: 'Day 1'}}
  />
);
