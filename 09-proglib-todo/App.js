import AsyncStorage from '@react-native-async-storage/async-storage';
import { useEffect, useState } from 'react';
import { Button, FlatList, Pressable, StyleSheet, Text, TextInput, View } from 'react-native';

export default function App() {
  const [text, setText] = useState('');
  const [tasks, setTasks] = useState([]);
  const [loaded, setLoaded] = useState(false);

  useEffect(() => {
    AsyncStorage.getItem('tasks')
      .then((s) => s && setTasks(JSON.parse(s)))
      .catch(console.warn)
      .finally(() => setLoaded(true));
  }, []);

  // Сохраняем только после загрузки, чтобы не затереть список пустым
  useEffect(() => {
    if (loaded) AsyncStorage.setItem('tasks', JSON.stringify(tasks)).catch(console.warn);
  }, [tasks, loaded]);

  const add = () => {
    const title = text.trim();
    if (!title || !loaded) return;
    setTasks([...tasks, { id: String(Date.now()), title, done: false }]);
    setText('');
  };
  const toggle = (id) => setTasks(tasks.map((t) => (t.id === id ? { ...t, done: !t.done } : t)));
  const remove = (id) => setTasks(tasks.filter((t) => t.id !== id));

  return (
    <View style={styles.screen}>
      <Text style={styles.title}>Список дел</Text>
      <TextInput style={styles.input} value={text} onChangeText={setText} onSubmitEditing={add} placeholder="Новая задача" />
      <Button title="Добавить" onPress={add} />
      <FlatList
        data={tasks}
        keyExtractor={(t) => t.id}
        ListEmptyComponent={<Text style={styles.row}>Задач пока нет</Text>}
        renderItem={({ item }) => (
          <View style={styles.line}>
            <Pressable style={styles.grow} onPress={() => toggle(item.id)}>
              <Text style={[styles.row, item.done && styles.done]}>{item.title}</Text>
            </Pressable>
            <Button title="✕" onPress={() => remove(item.id)} />
          </View>
        )}
      />
    </View>
  );
}

const styles = StyleSheet.create({
  screen: { flex: 1, padding: 24, paddingTop: 60, gap: 12, backgroundColor: '#fff' },
  title: { fontSize: 28, fontWeight: 'bold' },
  input: { borderWidth: 1, borderColor: '#ccc', borderRadius: 8, padding: 10 },
  line: { flexDirection: 'row', alignItems: 'center' },
  grow: { flex: 1 },
  row: { fontSize: 18, paddingVertical: 8 },
  done: { textDecorationLine: 'line-through', color: '#999' },
});
