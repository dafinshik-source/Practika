import { useState } from 'react';
import { Button, StyleSheet, Text, View } from 'react-native';

export default function App() {
  const [count, setCount] = useState(0);
  return (
    <View style={styles.screen}>
      <Text style={styles.title}>Моё первое приложение на Expo</Text>
      <Text style={styles.title}>Нажатий: {count}</Text>
      <Button title="Нажми меня" onPress={() => setCount(count + 1)} />
    </View>
  );
}

const styles = StyleSheet.create({
  screen: { flex: 1, alignItems: 'center', justifyContent: 'center', gap: 16, backgroundColor: '#fff' },
  title: { fontSize: 20 },
});
