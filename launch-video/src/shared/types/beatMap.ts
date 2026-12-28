export interface BeatMap {
  durationInSeconds: number;
  tempo: number;
  beatTimes: number[];
  beatEnergy: number[];
  downbeatTimes: number[];
  barEnergy: number[];
}
