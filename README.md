# Первое приложение Expo
    node -v
    npx create-expo-app MyApp --template blank
    (замените MyApp/App.js файлом App.js из этой папки)
    cd MyApp
    npx expo start
Телефон: отсканируйте QR в Expo Go (та же сеть Wi-Fi). Веб: клавиша `w`
(если попросит пакеты: `npx expo install react-dom react-native-web`).

Основные понятия: компонент — функция, возвращающая разметку; стили задаются через `StyleSheet`; точка входа — `App.js`;
`useState` хранит состояние, при его изменении экран перерисовывается.

Скриншоты (окно cmd и приложение) — в `screenshots/`.
