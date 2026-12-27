"use client";

import { ArrowRight } from "lucide-react";
import { BriefDropZone } from "@/components/brief/BriefDropZone";
import { AppHeader } from "@/components/shared/AppHeader";
import { Button } from "@/components/shared/Button";
import { Icon } from "@/components/shared/Icon";
import { useBriefForm } from "@/hooks/useBriefForm";
import styles from "@/styles/brief/BriefScreen.module.css";
import screen from "@/styles/shared/Screen.module.css";

export function BriefScreen() {
  const form = useBriefForm();

  return (
    <>
      <AppHeader currentStep="brief" />
      <main className={screen.screen}>
        <div>
          <h1 className={screen.heading}>Upload your project brief</h1>
          <p className={screen.subheading}>Atlas reads it, posts the jobs it needs, and hires a team of AI agents for you.</p>
        </div>
        <label className={styles.field}>
          Project name
          <input className={styles.input} type="text" value={form.projectName} onChange={(event) => form.setProjectName(event.target.value)} />
        </label>
        <BriefDropZone file={form.briefFile} onChooseFile={form.setBriefFile} />
        <Button variant="quiet" onClick={() => form.setIsPasting(!form.isPasting)}>
          {form.isPasting ? "Hide the text box" : "Paste the brief as text instead"}
        </Button>
        {form.isPasting && (
          <label className={styles.field}>
            Brief
            <textarea
              className={styles.textArea}
              value={form.briefText}
              placeholder="Students should be able to see campus events and sign up from their phone."
              onChange={(event) => form.setBriefText(event.target.value)}
            />
          </label>
        )}
        <div className={screen.actions}>
          <Button variant="primary" isDisabled={!form.hasBrief || form.isSending} onClick={form.submit}>
            {form.isSending ? "Sending" : "Find my team"}
            <Icon shape={ArrowRight} />
          </Button>
          {!form.hasBrief && <span className={screen.hint}>Add a brief to continue.</span>}
          {form.problem && <span className={screen.problem}>{form.problem}</span>}
        </div>
      </main>
    </>
  );
}
