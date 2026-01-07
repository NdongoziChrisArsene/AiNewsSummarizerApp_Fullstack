import React from "react";
import { NavigationContainer } from "@react-navigation/native";
import { createStackNavigator } from "@react-navigation/stack";
import HomeScreen from "../screens/HomeScreen";
import DetailScreen from "../screens/DetailScreen";

const Stack = createStackNavigator();

export default function AppNavigator() {
  return (
    <NavigationContainer>
      <Stack.Navigator>
        <Stack.Screen name="Home" component={HomeScreen} options={{ title: "AI News Summarizer" }} />
        <Stack.Screen name="Details" component={DetailScreen} options={{ title: "News Details" }} />
      </Stack.Navigator>
    </NavigationContainer>
  );
}
