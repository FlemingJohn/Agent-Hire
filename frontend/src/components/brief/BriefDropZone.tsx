"use client";

import { FileText, Upload } from "lucide-react";
import { useState, type DragEvent } from "react";
import { Button } from "@/components/shared/Button";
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

  if (file) {
    return (
      <div className={styles.chosenFile}>
        <Icon shape={FileText} />
        <b className={styles.dropLabel}>{file.name}</b>
        <Button variant="quiet" label={`Remove ${file.name}`} onClick={() => onChooseFile(null)}>Remove</Button>
      </div>
    );
  }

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
      <b className={styles.dropLabel}>Or drop a file here, or choose one</b>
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
