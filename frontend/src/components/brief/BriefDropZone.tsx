"use client";

import { Upload } from "lucide-react";
import { useState, type DragEvent } from "react";
import { Icon } from "@/components/shared/Icon";
import styles from "@/styles/brief/BriefScreen.module.css";
import type { BriefDropZoneProps } from "@/types/components/BriefDropZoneProps";

export function BriefDropZone({ file, onChooseFile }: BriefDropZoneProps) {
  const [isDragging, setIsDragging] = useState(false);

  const handleDrop = (event: DragEvent) => {
    event.preventDefault();
    setIsDragging(false);
    onChooseFile(event.dataTransfer.files[0] ?? null);
  };

  return (
    <label
      className={isDragging ? styles.dragging : styles.dropZone}
      onDragOver={(event) => {
        event.preventDefault();
        setIsDragging(true);
      }}
      onDragLeave={() => setIsDragging(false)}
      onDrop={handleDrop}
    >
      <Icon shape={Upload} />
      <b className={styles.dropLabel}>{file ? file.name : "Drop your brief here, or choose a file"}</b>
      <small className={styles.dropHint}>PDF, Markdown or plain text</small>
      <input
        className={styles.hiddenInput}
        type="file"
        accept=".pdf,.md,.txt"
        onChange={(event) => onChooseFile(event.target.files?.[0] ?? null)}
      />
    </label>
  );
}
