import React from "react";
import { View, Text, Image, ScrollView, StyleSheet } from "react-native";

export default function DetailScreen({ route }) {
  const { article } = route.params;

  return (
    <ScrollView style={styles.container}>
      {article.image_url ? (
        <Image source={{ uri: article.image_url }} style={styles.image} />
      ) : null}
      <Text style={styles.title}>{article.title}</Text>
      <Text style={styles.summary}>{article.summary}</Text>
      {article.translated_summary && (
        <>
          <Text style={styles.subtitle}>Translated Summary:</Text>
          <Text style={styles.translation}>{article.translated_summary}</Text>
        </>
      )}
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: { padding: 15, backgroundColor: "#fff" },
  image: { width: "100%", height: 200, borderRadius: 10, marginBottom: 10 },
  title: { fontSize: 22, fontWeight: "bold", marginBottom: 10 },
  summary: { fontSize: 16, lineHeight: 22 },
  subtitle: { fontSize: 18, fontWeight: "600", marginTop: 20 },
  translation: { fontSize: 16, color: "#555", marginTop: 8 },
});
