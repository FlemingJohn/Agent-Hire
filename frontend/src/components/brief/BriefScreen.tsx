"use client";

import { ArrowRight, FileText, LoaderCircle } from "lucide-react";
import { BriefDropZone } from "@/components/brief/BriefDropZone";
import { SampleBriefs } from "@/components/brief/SampleBriefs";
import { AppHeader } from "@/components/shared/AppHeader";
import { Button } from "@/components/shared/Button";
import { Icon } from "@/components/shared/Icon";
import { ScreenHeading } from "@/components/shared/ScreenHeading";
import { useBriefForm } from "@/hooks/useBriefForm";
import styles from "@/styles/brief/BriefScreen.module.css";
import screen from "@/styles/shared/Screen.module.css";

export function BriefScreen() {
  const form = useBriefForm();

  return (
    <>
      <AppHeader currentStep="brief" />
      <main className={screen.screen}>
        <ScreenHeading shape={FileText} title="What do you want to build?" text="Atlas reads your brief and hires a team of AI agents for it." />
        <div className={styles.form}>
          <div className={styles.writing}>
            <label className={styles.field}>
              Project name
              <input
                className={styles.input}
                type="text"
                maxLength={80}
                value={form.projectName}
                placeholder="For example, Clinic booking"
                onChange={(event) => form.setProjectName(event.target.value)}
              />
            </label>
            {!form.briefFile && (
              <label className={styles.field}>
                Brief
                <textarea
                  className={styles.textArea}
                  value={form.briefText}
                  placeholder="Who is it for, what should they be able to do, and what is out of scope?"
                  onChange={(event) => form.setBriefText(event.target.value)}
                />
              </label>
            )}
          </div>
          <div className={styles.side}>
            <SampleBriefs onChoose={form.chooseSample} />
            <BriefDropZone file={form.briefFile} onChooseFile={form.setBriefFile} />
          </div>
        </div>
        <div className={screen.actions}>
          <Button variant="primary" isDisabled={!form.hasBrief || form.isSending} onClick={form.submit}>
            {form.isSending ? "Sending your brief" : "Find my team"}
            <Icon shape={form.isSending ? LoaderCircle : ArrowRight} isSpinning={form.isSending} />
          </Button>
          {form.hint && <span className={screen.hint}>{form.hint}</span>}
          {form.problem && <span className={screen.problem} role="alert">{form.problem}</span>}
        </div>
      </main>
    </>
  );
}
