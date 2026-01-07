import React, { useEffect, useState } from "react";
import { View, Text, FlatList, RefreshControl, ActivityIndicator } from "react-native";
import { fetchNews } from "../api/newsApi";
import NewsCard from "../components/NewsCard";

export default function HomeScreen({ navigation }) {
  const [news, setNews] = useState([]);
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);

  const loadNews = async () => {
    try {
      setLoading(true);
      const data = await fetchNews();
      setNews(data);
    } catch (error) {
      console.log("Failed to load news:", error);
    } finally {
      setLoading(false);
      setRefreshing(false);
    }
  };

  useEffect(() => {
    loadNews();
  }, []);

  if (loading) {
    return (
      <View style={{ flex: 1, justifyContent: "center", alignItems: "center" }}>
        <ActivityIndicator size="large" />
      </View>
    );
  }

  return (
    <FlatList
      data={news}
      keyExtractor={(item) => item.id.toString()}
      renderItem={({ item }) => (
        <NewsCard
          title={item.title}
          summary={item.summary}
          image={item.image_url}
          onPress={() => navigation.navigate("Details", { article: item })}
        />
      )}
      refreshControl={<RefreshControl refreshing={refreshing} onRefresh={loadNews} />}
      contentContainerStyle={{ padding: 10 }}
    />
  );
}
