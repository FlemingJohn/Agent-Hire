let lastTurn: Promise<unknown> = Promise.resolve();

export function takeTurns<Result>(work: () => Promise<Result>): Promise<Result> {
  const turn = lastTurn.then(work);
  lastTurn = turn.catch(() => undefined);
  return turn;
}
