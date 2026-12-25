import { configureStore } from '@reduxjs/toolkit';
import { useEffect } from 'react';
import { Button, Pressable, StyleSheet, Text, View } from 'react-native';
import { Provider, useDispatch, useSelector } from 'react-redux';
import game, { MAX_MISSES, start, tap, timeout } from './gameSlice';

const store = configureStore({ reducer: { game } });

function Game() {
  const { score, misses, playing, cell, animal } = useSelector((s) => s.game);
  const dispatch = useDispatch();

  // Новый таймер на каждый ход
  useEffect(() => {
    if (!playing) return;
    const id = setTimeout(() => dispatch(timeout()), 1200);
    return () => clearTimeout(id);
  }, [playing, score, misses, cell, animal, dispatch]);

  return (
    <View style={styles.screen}>
      <Text style={styles.text}>Лови животных, панду не трогай!</Text>
      <Text style={styles.text}>Счёт: {score}   Ошибки: {misses}/{MAX_MISSES}</Text>
      <View style={styles.grid}>
        {Array.from({ length: 9 }, (_, i) => (
          <Pressable key={i} style={styles.cell} onPress={() => dispatch(tap(i))}>
            <Text style={styles.animal}>{playing && i === cell ? animal : ''}</Text>
          </Pressable>
        ))}
      </View>
      {!playing && <Button title={misses ? 'Ещё раз' : 'Старт'} onPress={() => dispatch(start())} />}
    </View>
  );
}

export default function App() {
  return (
    <Provider store={store}>
      <Game />
    </Provider>
  );
}

const styles = StyleSheet.create({
  screen: { flex: 1, alignItems: 'center', justifyContent: 'center', gap: 16, backgroundColor: '#fff' },
  text: { fontSize: 18 },
  grid: { width: 300, flexDirection: 'row', flexWrap: 'wrap' },
  cell: { width: 100, height: 100, borderWidth: 1, borderColor: '#ccc', alignItems: 'center', justifyContent: 'center' },
  animal: { fontSize: 48 },
});
