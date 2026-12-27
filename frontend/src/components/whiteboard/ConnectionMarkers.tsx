import { ClassLineMarkers } from "@/components/whiteboard/ClassLineMarkers";
import { TableLineMarkers } from "@/components/whiteboard/TableLineMarkers";
import styles from "@/styles/whiteboard/ConnectionMarkers.module.css";

export function ConnectionMarkers() {
  return (
    <svg className={styles.definitions} aria-hidden="true">
      <defs>
        <ClassLineMarkers />
        <TableLineMarkers />
      </defs>
    </svg>
  );
}
