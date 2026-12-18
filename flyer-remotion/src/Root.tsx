import React from 'react';
import {Composition} from 'remotion';
import {Flyer, FlyerProps} from './Flyer';
import {Ad15} from './Ad15';
import {takeFrames} from './timing';

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition
        id="FlyerVertical"
        component={Flyer as React.ComponentType<FlyerProps>}
        durationInFrames={takeFrames('film32')}
        fps={30}
        width={1080}
        height={1920}
        defaultProps={{variant: 'vertical'} as FlyerProps}
      />
      <Composition
        id="FlyerSquare"
        component={Flyer as React.ComponentType<FlyerProps>}
        durationInFrames={takeFrames('film32')}
        fps={30}
        width={1080}
        height={1080}
        defaultProps={{variant: 'square'} as FlyerProps}
      />
      <Composition
        id="FlyerAd15"
        component={Ad15}
        durationInFrames={takeFrames('ad15')}
        fps={30}
        width={1080}
        height={1920}
      />
    </>
  );
};
