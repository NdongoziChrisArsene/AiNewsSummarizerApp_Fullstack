import React from "react";
import { TouchableOpacity, View, Text, Image, StyleSheet } from "react-native";

export default function NewsCard({ title, summary, image, onPress }) {
  return (
    <TouchableOpacity onPress={onPress} style={styles.card}>
      {image ? <Image source={{ uri: image }} style={styles.image} /> : null}
      <View style={styles.textContainer}>
        <Text style={styles.title} numberOfLines={2}>{title}</Text>
        <Text style={styles.summary} numberOfLines={3}>{summary}</Text>
      </View>
    </TouchableOpacity>
  );
}

const styles = StyleSheet.create({
  card: {
    backgroundColor: "#fff",
    borderRadius: 12,
    shadowColor: "#000",
    shadowOpacity: 0.1,
    shadowRadius: 4,
    elevation: 3,
    marginBottom: 12,
    overflow: "hidden",
  },
  image: { width: "100%", height: 160 },
  textContainer: { padding: 10 },
  title: { fontSize: 18, fontWeight: "bold", marginBottom: 5 },
  summary: { color: "#555" },
});
