import React from "react";
import { LineIcon } from "@/shared/components/lineIcon/LineIcon";
import { useCssVariables } from "@/shared/hooks/useCssVariables";
import { useEnterProgress } from "@/shared/hooks/useEnterProgress";
import type { StackTileProps } from "./StackTile.interface";
import styles from "./StackTile.module.css";

export const StackTile: React.FC<StackTileProps> = ({ tile, delayFrames }) => {
  const motion = useEnterProgress(delayFrames);

  const tileRef = useCssVariables<HTMLDivElement>({
    "--tile-opacity": String(motion.opacity),
    "--tile-offset-y": `${motion.offsetY}px`,
  });

  return (
    <div ref={tileRef} className={styles.tile}>
      <div className={styles.iconBox}>
        <LineIcon name={tile.icon} size={34} />
      </div>
      <div className={styles.text}>
        <div className={styles.name}>{tile.name}</div>
        <div className={styles.use}>{tile.use}</div>
      </div>
    </div>
  );
};
