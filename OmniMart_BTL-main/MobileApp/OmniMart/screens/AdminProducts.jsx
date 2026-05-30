// screens/AdminProducts.jsx
import React, { useEffect, useState, useCallback } from "react";
import {
  View,
  Text,
  FlatList,
  Image,
  TouchableOpacity,
  Alert,
  ActivityIndicator,
  RefreshControl,
} from "react-native";
import { Ionicons } from "@expo/vector-icons";
import ScreenWrapper from "../components/ScreenWrapper";
import API_URL from "../config/api";
import AsyncStorage from "@react-native-async-storage/async-storage";
import { useFocusEffect, useNavigation } from "expo-router";

const AdminProducts = () => {
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);
  const navigation = useNavigation();

  const fetchProducts = async () => {
    try {
      const token = await AsyncStorage.getItem("token");
      const res = await fetch(`${API_URL}/admin/products`, {
        headers: { Authorization: `Bearer ${token}` },
      });
      const data = await res.json();
      setProducts(data);
    } catch (err) {
      Alert.alert("Lỗi", "Không thể tải danh sách sản phẩm");
    } finally {
      setLoading(false);
      setRefreshing(false);
    }
  };

  useFocusEffect(
    useCallback(() => {
      setLoading(true);
      fetchProducts();
    }, [])
  );

  const deleteProduct = (id, name) => {
    Alert.alert("Xác nhận xóa", `Xóa sản phẩm "${name}"?`, [
      { text: "Hủy", style: "cancel" },
      {
        text: "Xóa",
        style: "destructive",
        onPress: async () => {
          try {
            const token = await AsyncStorage.getItem("token");
            const res = await fetch(`${API_URL}/admin/products/${id}`, {
              method: "DELETE",
              headers: { Authorization: `Bearer ${token}` },
            });
            if (res.ok) {
              setProducts((prev) => prev.filter((p) => p.id !== id));
              Alert.alert("Thành công", "Sản phẩm đã bị xóa");
            } else {
              Alert.alert("Lỗi", "Không thể xóa sản phẩm");
            }
          } catch (err) {
            Alert.alert("Lỗi", "Không thể xóa sản phẩm");
          }
        },
      },
    ]);
  };

  const renderProduct = ({ item }) => (
    <View
      style={{
        flexDirection: "row",
        backgroundColor: "#fff",
        padding: 12,
        borderRadius: 12,
        marginBottom: 12,
        elevation: 2,
        shadowColor: "#000",
        shadowOpacity: 0.06,
        shadowRadius: 4,
        alignItems: "center",
      }}
    >
      <Image
        source={{ uri: item.image || "https://via.placeholder.com/80" }}
        style={{ width: 75, height: 75, borderRadius: 10 }}
      />
      <View style={{ flex: 1, marginLeft: 12 }}>
        <Text style={{ fontWeight: "bold", fontSize: 15 }} numberOfLines={2}>
          {item.name}
        </Text>
        <Text style={{ color: "#E36631", fontWeight: "700", marginTop: 3, fontSize: 15 }}>
          {item.price?.toLocaleString()}₫
        </Text>
        <Text style={{ color: "#888", fontSize: 12, marginTop: 2 }}>
          Danh mục ID: {item.category_id || "—"}
        </Text>
      </View>

      {/* Nút Sửa */}
      <TouchableOpacity
        onPress={() =>
          navigation.navigate("AddEditProduct", { product: { ...item, isAdminRoute: true } })
        }
        style={{
          backgroundColor: "#2196F3",
          padding: 9,
          borderRadius: 8,
          marginRight: 8,
          justifyContent: "center",
          alignItems: "center",
        }}
      >
        <Ionicons name="create-outline" size={18} color="#fff" />
      </TouchableOpacity>

      {/* Nút Xóa */}
      <TouchableOpacity
        onPress={() => deleteProduct(item.id, item.name)}
        style={{
          backgroundColor: "#F44336",
          padding: 9,
          borderRadius: 8,
          justifyContent: "center",
          alignItems: "center",
        }}
      >
        <Ionicons name="trash-outline" size={18} color="#fff" />
      </TouchableOpacity>
    </View>
  );

  return (
    <ScreenWrapper>
      {/* Header */}
      <View
        style={{
          flexDirection: "row",
          justifyContent: "space-between",
          alignItems: "center",
          marginBottom: 16,
        }}
      >
        <Text style={{ fontSize: 22, fontWeight: "bold", color: "#E36631" }}>
          Quản lý Sản phẩm
        </Text>
        <TouchableOpacity
          onPress={() => navigation.navigate("AddEditProduct", { product: null, isAdminRoute: true })}
          style={{
            flexDirection: "row",
            alignItems: "center",
            backgroundColor: "#E36631",
            paddingHorizontal: 14,
            paddingVertical: 9,
            borderRadius: 10,
            elevation: 2,
          }}
        >
          <Ionicons name="add-circle-outline" size={18} color="#fff" style={{ marginRight: 5 }} />
          <Text style={{ color: "#fff", fontWeight: "bold", fontSize: 14 }}>
            Đăng SP mới
          </Text>
        </TouchableOpacity>
      </View>

      {/* Số lượng */}
      <Text style={{ color: "#666", marginBottom: 10, fontSize: 13 }}>
        Tổng: <Text style={{ fontWeight: "bold", color: "#333" }}>{products.length}</Text> sản phẩm
      </Text>

      {loading ? (
        <ActivityIndicator size="large" color="#E36631" style={{ marginTop: 40 }} />
      ) : (
        <FlatList
          data={products}
          keyExtractor={(item) => String(item.id)}
          renderItem={renderProduct}
          refreshControl={
            <RefreshControl
              refreshing={refreshing}
              onRefresh={() => {
                setRefreshing(true);
                fetchProducts();
              }}
            />
          }
          ListEmptyComponent={
            <View style={{ alignItems: "center", marginTop: 60 }}>
              <Ionicons name="cube-outline" size={60} color="#ddd" />
              <Text style={{ textAlign: "center", marginTop: 12, color: "#999", fontSize: 15 }}>
                Chưa có sản phẩm nào
              </Text>
              <TouchableOpacity
                onPress={() => navigation.navigate("AddEditProduct", { product: null, isAdminRoute: true })}
                style={{
                  marginTop: 20,
                  backgroundColor: "#E36631",
                  paddingHorizontal: 24,
                  paddingVertical: 12,
                  borderRadius: 10,
                }}
              >
                <Text style={{ color: "#fff", fontWeight: "bold" }}>+ Đăng sản phẩm đầu tiên</Text>
              </TouchableOpacity>
            </View>
          }
        />
      )}
    </ScreenWrapper>
  );
};

export default AdminProducts;