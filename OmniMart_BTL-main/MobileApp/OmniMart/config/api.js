import { Platform } from "react-native";
import Constants from 'expo-constants';

// Tự động lấy IP của máy tính đang chạy Expo (Không cần gõ tay nữa)
const debuggerHost = Constants.expoConfig?.hostUri;
const MY_IP = debuggerHost ? debuggerHost.split(':')[0] : "10.223.44.11"; 

const API_URL = `http://${MY_IP}:3000`;

export default API_URL;
