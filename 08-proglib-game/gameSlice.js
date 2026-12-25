import { createSlice } from '@reduxjs/toolkit';

export const MAX_MISSES = 4;
const ANIMALS = ['🐶', '🐱', '🦊', '🐸', '🐼'];
const randomInt = (n) => Math.floor(Math.random() * n);
const newRound = () => ({ cell: randomInt(9), animal: ANIMALS[randomInt(ANIMALS.length)] });

const initialState = { score: 0, misses: 0, playing: false, ...newRound() };

const gameSlice = createSlice({
  name: 'game',
  initialState,
  reducers: {
    start: () => ({ ...initialState, ...newRound(), playing: true }),
    // Время вышло: обычное животное упущено — это ошибка, панду пропускать нужно
    timeout: (state) => {
      if (!state.playing) return;
      if (state.animal !== '🐼') state.misses += 1;
      state.playing = state.misses < MAX_MISSES;
      Object.assign(state, newRound());
    },
    tap: (state, { payload: cell }) => {
      if (!state.playing || cell !== state.cell) return;
      if (state.animal === '🐼') state.misses += 1;
      else state.score += 1;
      state.playing = state.misses < MAX_MISSES;
      Object.assign(state, newRound());
    },
  },
});

export const { start, timeout, tap } = gameSlice.actions;
export default gameSlice.reducer;
