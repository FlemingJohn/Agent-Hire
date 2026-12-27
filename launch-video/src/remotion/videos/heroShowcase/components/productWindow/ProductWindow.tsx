import React from "react";
import { Img } from "remotion";
import { useCssVariables } from "@/shared/hooks/useCssVariables";
import type { ProductWindowProps } from "./ProductWindow.interface";
import styles from "./ProductWindow.module.css";

export const ProductWindow: React.FC<ProductWindowProps> = ({
  brand,
  screenshotUrl,
  offsetY,
}) => {
  const windowRef = useCssVariables<HTMLDivElement>({
    "--card-color": brand.cardColor,
    "--border-color": brand.borderColor,
    "--window-offset-y": `${offsetY}px`,
  });

  return (
    <div ref={windowRef} className={styles.window}>
      <div className={styles.topBar}>
        <div className={styles.dots}>
          <div className={styles.dot} />
          <div className={styles.dot} />
          <div className={styles.dot} />
        </div>
        <div className={styles.addressBar} />
        <div className={styles.spacer} />
      </div>
      <Img src={screenshotUrl} className={styles.screenshot} />
    </div>
  );
};
