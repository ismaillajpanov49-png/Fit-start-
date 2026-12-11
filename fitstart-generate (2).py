#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
FitStart - генератор проекта (фаза 1-2).

Запуск: python3 fitstart-generate.py
Скрипт создаёт папку FitStart с готовым Android-проектом (Jetpack Compose + Room + DataStore),
скачивает Gradle wrapper и печатает, что делать дальше.
"""
import os
import stat
import urllib.request

def w(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as fh:
        fh.write(content.strip() + "\n")

ROOT = "FitStart"

# ---------------- Gradle ----------------

w("settings.gradle.kts", '''
pluginManagement {
    repositories {
        google {
            content {
                includeGroupByRegex("com\\\\.android.*")
                includeGroupByRegex("com\\\\.google.*")
                includeGroupByRegex("androidx.*")
            }
        }
        mavenCentral()
        gradlePluginPortal()
    }
}
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        mavenCentral()
    }
}
rootProject.name = "FitStart"
include(":app")
''')

w("build.gradle.kts", '''
// Root build file: only plugin versions, no logic.
plugins {
    alias(libs.plugins.android.application) apply false
    alias(libs.plugins.kotlin.android) apply false
    alias(libs.plugins.kotlin.compose) apply false
    alias(libs.plugins.ksp) apply false
}
''')

w("gradle.properties", '''
org.gradle.jvmargs=-Xmx2048m -Dfile.encoding=UTF-8
android.useAndroidX=true
kotlin.code.style=official
android.nonTransitiveRClass=true
''')

w("gradle/libs.versions.toml", '''
[versions]
agp = "8.7.3"
kotlin = "2.0.21"
ksp = "2.0.21-1.0.28"
coreKtx = "1.15.0"
lifecycle = "2.8.7"
activityCompose = "1.9.3"
composeBom = "2024.12.01"
navigationCompose = "2.8.5"
room = "2.6.1"
datastore = "1.1.1"
splashscreen = "1.0.1"

[libraries]
androidx-core-ktx = { group = "androidx.core", name = "core-ktx", version.ref = "coreKtx" }
androidx-lifecycle-runtime-ktx = { group = "androidx.lifecycle", name = "lifecycle-runtime-ktx", version.ref = "lifecycle" }
androidx-lifecycle-viewmodel-compose = { group = "androidx.lifecycle", name = "lifecycle-viewmodel-compose", version.ref = "lifecycle" }
androidx-activity-compose = { group = "androidx.activity", name = "activity-compose", version.ref = "activityCompose" }
androidx-compose-bom = { group = "androidx.compose", name = "compose-bom", version.ref = "composeBom" }
androidx-ui = { group = "androidx.compose.ui", name = "ui" }
androidx-ui-graphics = { group = "androidx.compose.ui", name = "ui-graphics" }
androidx-ui-tooling = { group = "androidx.compose.ui", name = "ui-tooling" }
androidx-ui-tooling-preview = { group = "androidx.compose.ui", name = "ui-tooling-preview" }
androidx-material3 = { group = "androidx.compose.material3", name = "material3" }
androidx-material-icons-extended = { group = "androidx.compose.material", name = "material-icons-extended" }
androidx-navigation-compose = { group = "androidx.navigation", name = "navigation-compose", version.ref = "navigationCompose" }
androidx-room-runtime = { group = "androidx.room", name = "room-runtime", version.ref = "room" }
androidx-room-ktx = { group = "androidx.room", name = "room-ktx", version.ref = "room" }
androidx-room-compiler = { group = "androidx.room", name = "room-compiler", version.ref = "room" }
androidx-datastore-preferences = { group = "androidx.datastore", name = "datastore-preferences", version.ref = "datastore" }
androidx-splashscreen = { group = "androidx.core", name = "core-splashscreen", version.ref = "splashscreen" }

[plugins]
android-application = { id = "com.android.application", version.ref = "agp" }
kotlin-android = { id = "org.jetbrains.kotlin.android", version.ref = "kotlin" }
kotlin-compose = { id = "org.jetbrains.kotlin.plugin.compose", version.ref = "kotlin" }
ksp = { id = "com.google.devtools.ksp", version.ref = "ksp" }
''')

w(".gitignore", '''
*.iml
.gradle
/local.properties
/.idea
.DS_Store
/build
/app/build
/captures
.externalNativeBuild
.cxx
''')

# ---------------- Модуль app ----------------

w("app/build.gradle.kts", '''
plugins {
    alias(libs.plugins.android.application)
    alias(libs.plugins.kotlin.android)
    alias(libs.plugins.kotlin.compose)
    alias(libs.plugins.ksp)
}

android {
    namespace = "com.fitstart.app"
    compileSdk = 35

    defaultConfig {
        applicationId = "com.fitstart.app"
        minSdk = 26
        targetSdk = 35
        versionCode = 1
        versionName = "0.1.0"
    }

    buildTypes {
        release {
            isMinifyEnabled = false
            proguardFiles(getDefaultProguardFile("proguard-android-optimize.txt"), "proguard-rules.pro")
        }
    }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions {
        jvmTarget = "17"
    }
    buildFeatures {
        compose = true
    }
}

dependencies {
    implementation(libs.androidx.core.ktx)
    implementation(libs.androidx.lifecycle.runtime.ktx)
    implementation(libs.androidx.lifecycle.viewmodel.compose)
    implementation(libs.androidx.activity.compose)
    implementation(platform(libs.androidx.compose.bom))
    implementation(libs.androidx.ui)
    implementation(libs.androidx.ui.graphics)
    implementation(libs.androidx.ui.tooling.preview)
    implementation(libs.androidx.material3)
    implementation(libs.androidx.material.icons.extended)
    implementation(libs.androidx.navigation.compose)
    implementation(libs.androidx.room.runtime)
    implementation(libs.androidx.room.ktx)
    ksp(libs.androidx.room.compiler)
    implementation(libs.androidx.datastore.preferences)
    implementation(libs.androidx.splashscreen)
    debugImplementation(libs.androidx.ui.tooling)
}
''')

w("app/proguard-rules.pro", '''
# Nothing custom yet.
''')

w("app/src/main/AndroidManifest.xml", '''
<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">

    <application
        android:allowBackup="true"
        android:label="@string/app_name"
        android:supportsRtl="true"
        android:theme="@style/Theme.FitStart">

        <activity
            android:name=".MainActivity"
            android:exported="true"
            android:theme="@style/Theme.FitStart">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>
</manifest>
''')

w("app/src/main/res/values/strings.xml", '''
<resources>
    <string name="app_name">FitStart</string>
</resources>
''')

w("app/src/main/res/values/themes.xml", '''
<resources>
    <style name="Theme.FitStart" parent="android:Theme.Material.Light.NoActionBar" />
</resources>
''')

w("app/src/main/res/values/colors.xml", '''
<resources>
    <color name="green_primary">#2E7D32</color>
</resources>
''')

# ---------------- Kotlin: entry, theme ----------------

w("app/src/main/java/com/fitstart/app/MainActivity.kt", '''
package com.fitstart.app

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import com.fitstart.app.ui.navigation.FitStartApp
import com.fitstart.app.ui.theme.FitStartTheme

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            FitStartTheme {
                FitStartApp()
            }
        }
    }
}
''')

w("app/src/main/java/com/fitstart/app/ui/theme/Color.kt", '''
package com.fitstart.app.ui.theme

import androidx.compose.ui.graphics.Color

val GreenPrimary = Color(0xFF2E7D32)
val GreenSecondary = Color(0xFF66BB6A)
val GreenTertiary = Color(0xFFA5D6A7)
val OrangeAccent = Color(0xFFFF8A65)

val DarkPrimary = Color(0xFF81C784)
val DarkSecondary = Color(0xFF4CAF50)
val DarkTertiary = Color(0xFF26A69A)
val DarkOrangeAccent = Color(0xFFFFAB91)
''')

w("app/src/main/java/com/fitstart/app/ui/theme/Theme.kt", '''
package com.fitstart.app.ui.theme

import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable

private val LightColorScheme = lightColorScheme(
    primary = GreenPrimary,
    secondary = GreenSecondary,
    tertiary = GreenTertiary
)

private val DarkColorScheme = darkColorScheme(
    primary = DarkPrimary,
    secondary = DarkSecondary,
    tertiary = DarkTertiary
)

@Composable
fun FitStartTheme(
    darkTheme: Boolean = isSystemInDarkTheme(),
    content: @Composable () -> Unit
) {
    val colorScheme = if (darkTheme) DarkColorScheme else LightColorScheme
    MaterialTheme(
        colorScheme = colorScheme,
        typography = Typography,
        content = content
    )
}
''')

w("app/src/main/java/com/fitstart/app/ui/theme/Type.kt", '''
package com.fitstart.app.ui.theme

import androidx.compose.material3.Typography

val Typography = Typography()
''')

# ---------------- Kotlin: навигация и экраны ----------------

w("app/src/main/java/com/fitstart/app/ui/navigation/Screen.kt", '''
package com.fitstart.app.ui.navigation

sealed class Screen(val route: String) {
    data object Splash : Screen("splash")
    data object Welcome : Screen("onboarding/welcome")
    data object ProfileSetup : Screen("onboarding/profile")
    data object InventorySetup : Screen("onboarding/inventory")
    data object GoalSetup : Screen("onboarding/goal")
    data object Main : Screen("main")
}
''')

w("app/src/main/java/com/fitstart/app/ui/navigation/FitStartNavHost.kt", '''
package com.fitstart.app.ui.navigation

import androidx.compose.runtime.Composable
import androidx.navigation.compose.NavHost
import androidx.navigation.compose.composable
import androidx.navigation.compose.rememberNavController
import com.fitstart.app.ui.screens.GoalSetupScreen
import com.fitstart.app.ui.screens.InventorySetupScreen
import com.fitstart.app.ui.screens.MainScreen
import com.fitstart.app.ui.screens.ProfileSetupScreen
import com.fitstart.app.ui.screens.SplashScreen
import com.fitstart.app.ui.screens.WelcomeScreen

@Composable
fun FitStartApp() {
    val navController = rememberNavController()
    NavHost(navController = navController, startDestination = Screen.Splash.route) {
        composable(Screen.Splash.route) {
            SplashScreen(onReady = { hasProfile ->
                navController.navigate(if (hasProfile) Screen.Main.route else Screen.Welcome.route) {
                    popUpTo(Screen.Splash.route) { inclusive = true }
                }
            })
        }
        composable(Screen.Welcome.route) {
            WelcomeScreen(onStart = { navController.navigate(Screen.ProfileSetup.route) })
        }
        composable(Screen.ProfileSetup.route) {
            ProfileSetupScreen(onNext = { navController.navigate(Screen.InventorySetup.route) })
        }
        composable(Screen.InventorySetup.route) {
            InventorySetupScreen(onNext = { navController.navigate(Screen.GoalSetup.route) })
        }
        composable(Screen.GoalSetup.route) {
            GoalSetupScreen(
                onFinish = {
                    navController.navigate(Screen.Main.route) {
                        popUpTo(Screen.Splash.route) { inclusive = true }
                    }
                }
            )
        }
        composable(Screen.Main.route) {
            MainScreen()
        }
    }
}
''')

w("app/src/main/java/com/fitstart/app/ui/screens/SplashScreen.kt", '''
package com.fitstart.app.ui.screens

import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import com.fitstart.app.data.profile.ProfileDataStore
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.first

@Composable
fun SplashScreen(onReady: (hasProfile: Boolean) -> Unit) {
    val context = LocalContext.current
    val dataStore = remember { ProfileDataStore(context) }

    LaunchedEffect(Unit) {
        delay(1200)
        val hasProfile = dataStore.profileFlow.first() != null
        onReady(hasProfile)
    }

    Box(modifier = Modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
        Column(horizontalAlignment = Alignment.CenterHorizontally) {
            Text("FitStart", style = MaterialTheme.typography.headlineLarge)
            Text("Твой старт в фитнесе", style = MaterialTheme.typography.bodyMedium)
            CircularProgressIndicator(modifier = Modifier.padding(top = 24.dp))
        }
    }
}
''')

w("app/src/main/java/com/fitstart/app/ui/screens/WelcomeScreen.kt", '''
package com.fitstart.app.ui.screens

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.Button
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp

@Composable
fun WelcomeScreen(onStart: () -> Unit) {
    Column(
        modifier = Modifier.fillMaxSize().padding(24.dp),
        verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Text("Добро пожаловать в FitStart", style = MaterialTheme.typography.headlineMedium)
        Text(
            "Тренировки с собственным весом и резинками, питание и знания — в одном приложении.",
            style = MaterialTheme.typography.bodyMedium,
            modifier = Modifier.padding(top = 12.dp)
        )
        Button(onClick = onStart, modifier = Modifier.padding(top = 24.dp)) {
            Text("Начать")
        }
    }
}
''')

w("app/src/main/java/com/fitstart/app/ui/screens/MainScreen.kt", '''
package com.fitstart.app.ui.screens

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.FitnessCenter
import androidx.compose.material.icons.filled.Home
import androidx.compose.material.icons.filled.MenuBook
import androidx.compose.material.icons.filled.Restaurant
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.NavigationBar
import androidx.compose.material3.NavigationBarItem
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp

private data class MainTab(val label: String, val icon: ImageVector)

@Composable
fun MainScreen() {
    val tabs = listOf(
        MainTab("Домой", Icons.Filled.Home),
        MainTab("Тренировки", Icons.Filled.FitnessCenter),
        MainTab("Питание", Icons.Filled.Restaurant),
        MainTab("Знания", Icons.Filled.MenuBook)
    )
    var selected by rememberSaveable { mutableIntStateOf(0) }

    Scaffold(
        bottomBar = {
            NavigationBar {
                tabs.forEachIndexed { index, tab ->
                    NavigationBarItem(
                        selected = selected == index,
                        onClick = { selected = index },
                        icon = { Icon(tab.icon, contentDescription = tab.label) },
                        label = { Text(tab.label) }
                    )
                }
            }
        }
    ) { padding ->
        Box(modifier = Modifier.padding(padding)) {
            when (selected) {
                0 -> HomeStub()
                1 -> WorkoutSection()
                2 -> StubScreen("Питание", "Дневник питания и поиск продуктов появятся в фазе 5.")
                else -> StubScreen("Знания", "Статьи о тренировках, питании и восстановлении появятся в фазе 6.")
            }
        }
    }
}

@Composable
private fun HomeStub() {
    Column(
        modifier = Modifier.fillMaxSize().padding(24.dp),
        verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Text("Домой", style = MaterialTheme.typography.headlineMedium)
        Text(
            "Здесь появится дашборд: вес, тренировка дня, питание, советы и индикатор плато.",
            style = MaterialTheme.typography.bodyMedium,
            textAlign = TextAlign.Center,
            modifier = Modifier.padding(top = 8.dp)
        )
    }
}

@Composable
private fun StubScreen(title: String, description: String) {
    Column(
        modifier = Modifier.fillMaxSize().padding(24.dp),
        verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Text(title, style = MaterialTheme.typography.headlineMedium)
        Text(
            description,
            style = MaterialTheme.typography.bodyMedium,
            textAlign = TextAlign.Center,
            modifier = Modifier.padding(top = 8.dp)
        )
    }
}
''')

w("app/src/main/java/com/fitstart/app/ui/screens/ProfileSetupScreen.kt", '''
package com.fitstart.app.ui.screens

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Button
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.RadioButton
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import com.fitstart.app.data.profile.Gender
import com.fitstart.app.data.profile.ProfileDataStore
import com.fitstart.app.data.profile.UserProfile
import kotlinx.coroutines.launch

@Composable
fun ProfileSetupScreen(onNext: () -> Unit) {
    val context = LocalContext.current
    val dataStore = remember { ProfileDataStore(context) }
    val scope = rememberCoroutineScope()

    var gender by rememberSaveable { mutableStateOf(Gender.MALE) }
    var ageText by rememberSaveable { mutableStateOf("") }
    var heightText by rememberSaveable { mutableStateOf("") }
    var weightText by rememberSaveable { mutableStateOf("") }

    val age = ageText.toIntOrNull()
    val height = heightText.toIntOrNull()
    val weight = weightText.toDoubleOrNull()
    val valid = age != null && age in 14..100 &&
        height != null && height in 120..250 &&
        weight != null && weight in 30.0..300.0

    Column(
        modifier = Modifier.fillMaxWidth().verticalScroll(rememberScrollState()).padding(24.dp),
        verticalArrangement = Arrangement.spacedBy(16.dp)
    ) {
        Text("Профиль", style = MaterialTheme.typography.headlineMedium)

        Row(verticalAlignment = Alignment.CenterVertically) {
            RadioButton(selected = gender == Gender.MALE, onClick = { gender = Gender.MALE })
            Text("Мужчина", modifier = Modifier.padding(end = 16.dp))
            RadioButton(selected = gender == Gender.FEMALE, onClick = { gender = Gender.FEMALE })
            Text("Женщина")
        }

        OutlinedTextField(
            value = ageText,
            onValueChange = { ageText = it.filter { ch -> ch.isDigit() }.take(3) },
            label = { Text("Возраст, лет") },
            isError = age != null && age !in 14..100,
            modifier = Modifier.fillMaxWidth()
        )
        OutlinedTextField(
            value = heightText,
            onValueChange = { heightText = it.filter { ch -> ch.isDigit() }.take(3) },
            label = { Text("Рост, см") },
            isError = height != null && height !in 120..250,
            modifier = Modifier.fillMaxWidth()
        )
        OutlinedTextField(
            value = weightText,
            onValueChange = {
                weightText = it.filter { ch -> ch.isDigit() || ch == '.' || ch == ',' }
                    .replace(',', '.')
                    .take(6)
            },
            label = { Text("Вес, кг") },
            isError = weight != null && weight !in 30.0..300.0,
            modifier = Modifier.fillMaxWidth()
        )

        Button(
            onClick = {
                if (age != null && height != null && weight != null) {
                    scope.launch {
                        dataStore.save(
                            UserProfile(
                                gender = gender,
                                age = age,
                                heightCm = height,
                                weightKg = weight
                            )
                        )
                        onNext()
                    }
                }
            },
            enabled = valid,
            modifier = Modifier.fillMaxWidth()
        ) {
            Text("Сохранить")
        }
    }
}
''')

w("app/src/main/java/com/fitstart/app/ui/screens/InventorySetupScreen.kt", '''
package com.fitstart.app.ui.screens

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Button
import androidx.compose.material3.Checkbox
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Slider
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import com.fitstart.app.data.profile.BandInventoryDataStore
import kotlinx.coroutines.launch
import kotlin.math.roundToInt

data class BandOption(val color: String, val minLb: Int, val maxLb: Int)

val AVAILABLE_BANDS = listOf(
    BandOption("Жёлтая", 5, 15),
    BandOption("Красная", 15, 35),
    BandOption("Зелёная", 35, 55),
    BandOption("Синяя", 55, 85),
    BandOption("Чёрная", 85, 125),
    BandOption("Фиолетовая", 125, 175)
)

@Composable
fun InventorySetupScreen(onNext: () -> Unit) {
    val context = LocalContext.current
    val dataStore = remember { BandInventoryDataStore(context) }
    val scope = rememberCoroutineScope()

    var selected by rememberSaveable { mutableStateOf(setOf("Жёлтая")) }
    var level by rememberSaveable { mutableIntStateOf(30) }

    Column(
        modifier = Modifier.fillMaxWidth().verticalScroll(rememberScrollState()).padding(24.dp),
        verticalArrangement = Arrangement.spacedBy(12.dp)
    ) {
        Text("Инвентарь", style = MaterialTheme.typography.headlineMedium)
        Text("Отметьте ленты, которые у вас есть:")

        AVAILABLE_BANDS.forEach { band ->
            Row(
                verticalAlignment = Alignment.CenterVertically,
                modifier = Modifier.fillMaxWidth()
            ) {
                Checkbox(
                    checked = band.color in selected,
                    onCheckedChange = { checked ->
                        selected = if (checked) selected + band.color else selected - band.color
                    }
                )
                Text("${band.color} — ${band.minLb}–${band.maxLb} lb")
            }
        }

        Text("Текущий уровень нагрузки: $level / 100")
        Slider(
            value = level.toFloat(),
            onValueChange = { level = it.roundToInt() },
            valueRange = 0f..100f
        )

        Button(
            onClick = { scope.launch { dataStore.save(selected, level); onNext() } },
            enabled = selected.isNotEmpty(),
            modifier = Modifier.fillMaxWidth()
        ) {
            Text("Сохранить")
        }
    }
}
''')

w("app/src/main/java/com/fitstart/app/ui/screens/GoalSetupScreen.kt", '''
package com.fitstart.app.ui.screens

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Button
import androidx.compose.material3.Card
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.RadioButton
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import com.fitstart.app.data.profile.ActivityLevel
import com.fitstart.app.data.profile.Goal
import com.fitstart.app.data.profile.ProfileDataStore
import com.fitstart.app.domain.FitnessCalculator
import kotlinx.coroutines.launch

@Composable
fun GoalSetupScreen(onFinish: () -> Unit) {
    val context = LocalContext.current
    val dataStore = remember { ProfileDataStore(context) }
    val scope = rememberCoroutineScope()
    val profile by dataStore.profileFlow.collectAsState(initial = null)

    var goal by rememberSaveable { mutableStateOf(Goal.LOSE) }
    var activity by rememberSaveable { mutableStateOf(ActivityLevel.MODERATE) }

    Column(
        modifier = Modifier.fillMaxWidth().verticalScroll(rememberScrollState()).padding(24.dp),
        verticalArrangement = Arrangement.spacedBy(12.dp)
    ) {
        Text("Цель", style = MaterialTheme.typography.headlineMedium)

        Text("Что вы хотите?")
        listOf(
            "Похудеть" to Goal.LOSE,
            "Поддерживать вес" to Goal.MAINTAIN,
            "Набрать мышечную массу" to Goal.GAIN
        ).forEach { (label, g) ->
            Row(verticalAlignment = Alignment.CenterVertically) {
                RadioButton(selected = goal == g, onClick = { goal = g })
                Text(label)
            }
        }

        Text("Уровень активности")
        listOf(
            "Сидячий образ жизни" to ActivityLevel.SEDENTARY,
            "Лёгкая активность (1–3 дня в неделю)" to ActivityLevel.LIGHT,
            "Умеренная (3–5 дней)" to ActivityLevel.MODERATE,
            "Активная (6–7 дней)" to ActivityLevel.ACTIVE,
            "Спорт каждый день" to ActivityLevel.VERY_ACTIVE
        ).forEach { (label, a) ->
            Row(verticalAlignment = Alignment.CenterVertically) {
                RadioButton(selected = activity == a, onClick = { activity = a })
                Text(label)
            }
        }

        profile?.let { base ->
            val preview = base.copy(goal = goal, activity = activity, targetCalories = null)
            Card(modifier = Modifier.fillMaxWidth()) {
                Column(modifier = Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(4.dp)) {
                    Text("Нормы после сохранения:", style = MaterialTheme.typography.labelLarge)
                    Text("Базовый обмен: ${FitnessCalculator.bmr(preview)} ккал")
                    Text("Суточный расход: ${FitnessCalculator.tdee(preview)} ккал")
                    Text("Цель: ${FitnessCalculator.targetCalories(preview)} ккал")
                    val m = FitnessCalculator.macros(preview)
                    Text("Белки ${m.proteinG} г · Жиры ${m.fatG} г · Углеводы ${m.carbG} г")
                }
            }
        }

        Button(
            onClick = {
                scope.launch {
                    profile?.let { cur ->
                        dataStore.save(cur.copy(goal = goal, activity = activity, targetCalories = null))
                    }
                    onFinish()
                }
            },
            enabled = profile != null,
            modifier = Modifier.fillMaxWidth()
        ) {
            Text("Готово")
        }
    }
}
''')

# ---------------- Kotlin: данные ----------------

w("app/src/main/java/com/fitstart/app/data/local/DatabaseProvider.kt", '''
package com.fitstart.app.data.local

import android.content.Context
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch

/** Единая точка доступа к базе: ленивое создание + автонаполнение при первом запуске. */
object DatabaseProvider {
    @Volatile
    private var instance: FitStartDatabase? = null

    fun get(context: Context): FitStartDatabase =
        instance ?: synchronized(this) {
            instance ?: build(context.applicationContext).also { instance = it }
        }

    private fun build(context: Context): FitStartDatabase {
        val db = FitStartDatabase.build(context)
        CoroutineScope(Dispatchers.IO).launch {
            try {
                if (db.exerciseDao().getAll().isEmpty()) {
                    val ids = db.exerciseDao().insertAll(SeedData.exercises())
                    db.exerciseDao().insertVariants(SeedData.variants(ids))
                }
            } catch (_: Exception) {
                // Не критично: база наполнится при следующем запуске приложения.
            }
        }
        return db
    }
}
''')

w("app/src/main/java/com/fitstart/app/data/local/SeedData.kt", '''
package com.fitstart.app.data.local

/**
 * Стартовый набор упражнений и вариантов с лентами (фаза 3).
 * Сложность: вес ленты 5 lb -> 10 ... 175 lb -> 90;
 * упор: стопы +0, дверь +5, стена +10; хват: полный +0, полухват +5, крюк +10.
 */
object SeedData {

    const val BODYWEIGHT = "Свой вес"

    private data class VariantSpec(
        val color: String,
        val minLb: Int,
        val maxLb: Int,
        val anchor: String,
        val grip: String,
        val score: Int
    )

    private data class ExerciseSpec(
        val name: String,
        val category: String,
        val bodyWeightOnly: Boolean,
        val description: String,
        val muscles: List<String>,
        val variants: List<VariantSpec>
    )

    private fun bandScore(minLb: Int): Int =
        (10 + Math.round((minLb - 5) * 80.0 / 170.0)).toInt()

    private fun bandVariant(color: String, minLb: Int, maxLb: Int, anchor: String, grip: String): VariantSpec {
        val anchorPenalty = when (anchor) {
            "door" -> 5
            "wall" -> 10
            else -> 0
        }
        val gripPenalty = when (grip) {
            "half" -> 5
            "hook" -> 10
            else -> 0
        }
        return VariantSpec(
            color, minLb, maxLb, anchor, grip,
            (bandScore(minLb) + anchorPenalty + gripPenalty).coerceAtMost(100)
        )
    }

    private fun bodyweight(anchor: String, grip: String, score: Int = 20): VariantSpec =
        VariantSpec(BODYWEIGHT, 0, 0, anchor, grip, score)

    private val specs = listOf(
        // Грудь
        ExerciseSpec(
            "Отжимания", "Грудь", true,
            "Классические отжимания от пола. Держите корпус прямым, локти под 45 градусов.",
            listOf("Грудь", "Трицепс", "Плечи"),
            listOf(bodyweight("hand", "full"))
        ),
        ExerciseSpec(
            "Отжимания от стены", "Грудь", true,
            "Отжимания от стены — самый лёгкий вариант для старта.",
            listOf("Грудь", "Трицепс"),
            listOf(bodyweight("wall", "full", score = 10))
        ),
        ExerciseSpec(
            "Жим лентой лёжа", "Грудь", false,
            "Лягте на спину, лента под лопатками, концы в руках. Жмите вверх до выпрямления рук.",
            listOf("Грудь", "Трицепс"),
            listOf(
                bandVariant("Красная", 15, 35, "foot", "full"),
                bandVariant("Зелёная", 35, 55, "foot", "full"),
                bandVariant("Синяя", 55, 85, "foot", "full"),
                bandVariant("Чёрная", 85, 125, "foot", "full")
            )
        ),
        // Спина
        ExerciseSpec(
            "Тяга ленты сидя", "Спина", false,
            "Сядьте, ноги вытянуты вперёд, лента на стопах. Тяните концы к поясу, сводя лопатки.",
            listOf("Спина", "Бицепс"),
            listOf(
                bandVariant("Красная", 15, 35, "foot", "full"),
                bandVariant("Зелёная", 35, 55, "foot", "full"),
                bandVariant("Синяя", 55, 85, "foot", "full"),
                bandVariant("Чёрная", 85, 125, "foot", "full")
            )
        ),
        ExerciseSpec(
            "Супермен", "Спина", true,
            "Лёжа на животе, одновременно поднимайте прямые руки и ноги. Задержитесь на 2 секунды.",
            listOf("Спина", "Поясница"),
            listOf(bodyweight("foot", "full"))
        ),
        ExerciseSpec(
            "Тяга ленты в проёме", "Спина", false,
            "Закрепите ленту на двери на уровне груди. Тяните концы к себе, не поднимая плечи.",
            listOf("Спина"),
            listOf(
                bandVariant("Красная", 15, 35, "door", "full"),
                bandVariant("Зелёная", 35, 55, "door", "full"),
                bandVariant("Синяя", 55, 85, "door", "full")
            )
        ),
        // Ноги
        ExerciseSpec(
            "Приседания", "Ноги", true,
            "Приседания с собственным весом. Спина прямая, колени не выходят за носки.",
            listOf("Квадрицепсы", "Ягодицы"),
            listOf(bodyweight("foot", "full"))
        ),
        ExerciseSpec(
            "Приседания с лентой", "Ноги", false,
            "Лента под стопами, концы у плеч. Приседайте, сохраняя натяжение.",
            listOf("Квадрицепсы", "Ягодицы"),
            listOf(
                bandVariant("Красная", 15, 35, "foot", "full"),
                bandVariant("Зелёная", 35, 55, "foot", "full"),
                bandVariant("Синяя", 55, 85, "foot", "full"),
                bandVariant("Чёрная", 85, 125, "foot", "full")
            )
        ),
        ExerciseSpec(
            "Румынская тяга с лентой", "Ноги", false,
            "Встаньте на ленту обеими стопами. Наклоняйтесь вперёд с прямой спиной, таз назад.",
            listOf("Бицепс бедра", "Ягодицы"),
            listOf(
                bandVariant("Зелёная", 35, 55, "foot", "full"),
                bandVariant("Синяя", 55, 85, "foot", "full"),
                bandVariant("Чёрная", 85, 125, "foot", "full")
            )
        ),
        ExerciseSpec(
            "Ягодичный мостик", "Ноги", true,
            "Лёжа на спине, колени согнуты. Поднимайте таз вверх, сжимая ягодицы.",
            listOf("Ягодицы"),
            listOf(bodyweight("foot", "full"))
        ),
        // Плечи
        ExerciseSpec(
            "Жим ленты вверх", "Плечи", false,
            "Встаньте на ленту, концы в руках у плеч. Жмите вверх над головой.",
            listOf("Плечи", "Трицепс"),
            listOf(
                bandVariant("Красная", 15, 35, "foot", "full"),
                bandVariant("Зелёная", 35, 55, "foot", "full"),
                bandVariant("Синяя", 55, 85, "foot", "full"),
                bandVariant("Чёрная", 85, 125, "foot", "full")
            )
        ),
        ExerciseSpec(
            "Разведения в стороны", "Плечи", false,
            "Ноги на ленте, концы в руках. Поднимайте прямые руки в стороны до уровня плеч.",
            listOf("Плечи"),
            listOf(
                bandVariant("Красная", 15, 35, "foot", "half"),
                bandVariant("Зелёная", 35, 55, "foot", "half"),
                bandVariant("Синяя", 55, 85, "foot", "half")
            )
        ),
        // Core
        ExerciseSpec(
            "Планка", "Core", true,
            "Стойка на предплечьях и носках, тело прямое. Держите 30-60 секунд.",
            listOf("Пресс", "Поясница"),
            listOf(bodyweight("hand", "full"))
        ),
        ExerciseSpec(
            "Скручивания", "Core", true,
            "Лёжа на спине, колени согнуты. Поднимайте плечи, напрягая пресс.",
            listOf("Пресс"),
            listOf(bodyweight("foot", "full"))
        ),
        ExerciseSpec(
            "Русские скручивания", "Core", true,
            "Сидя на полу, слегка отклонитесь назад и поворачивайте корпус в стороны.",
            listOf("Пресс", "Косые мышцы"),
            listOf(bodyweight("foot", "full", score = 25))
        ),
        // Full-body
        ExerciseSpec(
            "Берпи", "Full-body", true,
            "Приседание, упор лёжа, отжимание, прыжок вверх. Упражнение на всё тело.",
            listOf("Всё тело"),
            listOf(bodyweight("foot", "full", score = 30))
        ),
        ExerciseSpec(
            "Гоблет-присед с лентой", "Full-body", false,
            "Натяните ленту перед грудью и приседайте, удерживая натяжение.",
            listOf("Квадрицепсы", "Ягодицы", "Спина"),
            listOf(
                bandVariant("Зелёная", 35, 55, "foot", "full"),
                bandVariant("Синяя", 55, 85, "foot", "full"),
                bandVariant("Чёрная", 85, 125, "foot", "full")
            )
        )
    )

    fun exercises(): List<ExerciseEntity> = specs.map {
        ExerciseEntity(
            name = it.name,
            category = it.category,
            bodyWeightOnly = it.bodyWeightOnly,
            description = it.description,
            muscleGroups = it.muscles
        )
    }

    fun variants(ids: List<Long>): List<BandVariantEntity> {
        val result = mutableListOf<BandVariantEntity>()
        specs.forEachIndexed { index, spec ->
            val exerciseId = ids.getOrNull(index) ?: return@forEachIndexed
            spec.variants.forEach { v ->
                result += BandVariantEntity(
                    exerciseId = exerciseId,
                    bandColor = v.color,
                    rangeMinLb = v.minLb,
                    rangeMaxLb = v.maxLb,
                    anchorType = v.anchor,
                    gripType = v.grip,
                    difficultyScore = v.score
                )
            }
        }
        return result
    }
}
''')

w("app/src/main/java/com/fitstart/app/ui/screens/WorkoutScreens.kt", '''
package com.fitstart.app.ui.screens

import androidx.activity.compose.BackHandler
import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.ArrowBack
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.FilterChip
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableLongStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import com.fitstart.app.data.local.BandVariantEntity
import com.fitstart.app.data.local.DatabaseProvider
import com.fitstart.app.data.local.ExerciseEntity
import com.fitstart.app.data.local.SeedData
import com.fitstart.app.data.profile.BandInventoryDataStore
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.delay
import kotlinx.coroutines.withContext

/** Раздел «Тренировки»: список упражнений с переходом к деталям и назад. */
@Composable
fun WorkoutSection() {
    var selectedExerciseId by rememberSaveable { mutableLongStateOf(-1L) }
    val id = selectedExerciseId
    if (id > 0) {
        BackHandler { selectedExerciseId = -1L }
        ExerciseDetailScreen(exerciseId = id, onBack = { selectedExerciseId = -1L })
    } else {
        WorkoutLibraryScreen(onOpenExercise = { selectedExerciseId = it })
    }
}

@Composable
fun WorkoutLibraryScreen(onOpenExercise: (Long) -> Unit) {
    val context = LocalContext.current
    val categories = listOf("Грудь", "Спина", "Ноги", "Плечи", "Core", "Full-body")
    var selected by rememberSaveable { mutableStateOf(categories.first()) }
    var exercises by remember { mutableStateOf(listOf<ExerciseEntity>()) }
    var done by remember { mutableStateOf(false) }

    LaunchedEffect(selected) {
        val dao = DatabaseProvider.get(context).exerciseDao()
        withContext(Dispatchers.IO) {
            repeat(20) {
                val loaded = dao.getByCategory(selected)
                if (loaded.isNotEmpty()) {
                    exercises = loaded
                    return@withContext
                }
                delay(300)
            }
        }
        done = true
    }

    Column(modifier = Modifier.fillMaxSize()) {
        Row(
            modifier = Modifier.horizontalScroll(rememberScrollState())
                .padding(horizontal = 12.dp, vertical = 8.dp)
        ) {
            categories.forEach { category ->
                FilterChip(
                    selected = category == selected,
                    onClick = { selected = category },
                    label = { Text(category) },
                    modifier = Modifier.padding(end = 8.dp)
                )
            }
        }

        if (exercises.isEmpty()) {
            Box(modifier = Modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
                if (done) {
                    Text("Упражнения появятся через несколько секунд после первого запуска.")
                } else {
                    CircularProgressIndicator()
                }
            }
        } else {
            LazyColumn(contentPadding = PaddingValues(12.dp)) {
                items(exercises) { exercise ->
                    Card(
                        modifier = Modifier.fillMaxWidth()
                            .padding(bottom = 8.dp)
                            .clickable { onOpenExercise(exercise.id) }
                    ) {
                        Column(modifier = Modifier.padding(16.dp)) {
                            Text(exercise.name, style = MaterialTheme.typography.titleMedium)
                            Text(
                                exercise.muscleGroups.joinToString(" · "),
                                style = MaterialTheme.typography.bodySmall,
                                color = MaterialTheme.colorScheme.onSurfaceVariant
                            )
                        }
                    }
                }
            }
        }
    }
}

@Composable
fun ExerciseDetailScreen(exerciseId: Long, onBack: () -> Unit) {
    val context = LocalContext.current
    val inventory = remember { BandInventoryDataStore(context) }
    val inv by inventory.inventoryFlow.collectAsState(initial = null)

    var exercise by remember { mutableStateOf<ExerciseEntity?>(null) }
    var variants by remember { mutableStateOf(listOf<BandVariantEntity>()) }

    LaunchedEffect(exerciseId) {
        withContext(Dispatchers.IO) {
            val db = DatabaseProvider.get(context)
            exercise = db.exerciseDao().getById(exerciseId)
            variants = db.exerciseDao().getVariants(exerciseId)
        }
    }

    val level = inv?.levelScore ?: 30
    val available = inv?.selectedColors ?: emptySet()
    val candidates = variants.filter { it.bandColor == SeedData.BODYWEIGHT || it.bandColor in available }
    val recommended = candidates.filter { it.difficultyScore >= level }
        .minByOrNull { it.difficultyScore }
        ?: candidates.maxByOrNull { it.difficultyScore }

    Column(modifier = Modifier.fillMaxSize()) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            IconButton(onClick = onBack) {
                Icon(Icons.AutoMirrored.Filled.ArrowBack, contentDescription = "Назад")
            }
        }

        val ex = exercise
        if (ex == null) {
            Box(modifier = Modifier.fillMaxWidth().weight(1f), contentAlignment = Alignment.Center) {
                CircularProgressIndicator()
            }
        } else {
            Column(
                modifier = Modifier.fillMaxWidth()
                    .weight(1f)
                    .verticalScroll(rememberScrollState())
                    .padding(horizontal = 16.dp)
            ) {
                Text(ex.name, style = MaterialTheme.typography.headlineSmall)
                Text(
                    ex.category + " · " + ex.muscleGroups.joinToString(" · "),
                    style = MaterialTheme.typography.bodySmall,
                    color = MaterialTheme.colorScheme.onSurfaceVariant,
                    modifier = Modifier.padding(top = 4.dp)
                )
                Text(
                    ex.description,
                    style = MaterialTheme.typography.bodyMedium,
                    modifier = Modifier.padding(top = 12.dp)
                )

                if (variants.isEmpty()) {
                    Text(
                        "Упражнение выполняется без ленты.",
                        modifier = Modifier.padding(top = 16.dp)
                    )
                } else {
                    Text(
                        "Варианты нагрузки",
                        style = MaterialTheme.typography.titleMedium,
                        modifier = Modifier.padding(top = 16.dp)
                    )
                    variants.sortedBy { it.difficultyScore }.forEach { v ->
                        val isRecommended = v.id == recommended?.id
                        Card(
                            colors = if (isRecommended) CardDefaults.cardColors(
                                containerColor = MaterialTheme.colorScheme.primaryContainer
                            ) else CardDefaults.cardColors(),
                            modifier = Modifier.fillMaxWidth().padding(top = 8.dp)
                        ) {
                            Column(modifier = Modifier.padding(12.dp)) {
                                Text(
                                    v.bandColor + if (v.minLb > 0) " (${v.minLb}-${v.maxLb} lb)" else "",
                                    style = MaterialTheme.typography.titleSmall
                                )
                                Text(
                                    anchorLabel(v.anchorType) + " · " + gripLabel(v.gripType) +
                                        " · сложность " + v.difficultyScore + "/100",
                                    style = MaterialTheme.typography.bodySmall
                                )
                                if (isRecommended) {
                                    Text(
                                        "Рекомендуем для вашего уровня ($level/100)",
                                        style = MaterialTheme.typography.labelMedium,
                                        color = MaterialTheme.colorScheme.primary
                                    )
                                }
                            }
                        }
                    }
                }
            }
        }
    }
}

private fun anchorLabel(anchor: String): String = when (anchor) {
    "foot" -> "Упор: стопы"
    "door" -> "Упор: дверь"
    "wall" -> "Упор: стена"
    else -> "Упор: в руке"
}

private fun gripLabel(grip: String): String = when (grip) {
    "half" -> "Хват: полухват"
    "hook" -> "Хват: крюк"
    else -> "Хват: полный"
}
''')

w("app/src/main/java/com/fitstart/app/data/local/Converters.kt", '''
package com.fitstart.app.data.local

import androidx.room.TypeConverter

class Converters {
    @TypeConverter
    fun fromStringList(value: List<String>?): String = value?.joinToString(",") ?: ""

    @TypeConverter
    fun toStringList(value: String): List<String> =
        if (value.isBlank()) emptyList() else value.split(",")

    @TypeConverter
    fun fromLongList(value: List<Long>?): String = value?.joinToString(",") ?: ""

    @TypeConverter
    fun toLongList(value: String): List<Long> =
        if (value.isBlank()) emptyList() else value.split(",").map { it.toLong() }
}
''')

w("app/src/main/java/com/fitstart/app/data/local/Entities.kt", '''
package com.fitstart.app.data.local

import androidx.room.Entity
import androidx.room.ForeignKey
import androidx.room.Index
import androidx.room.PrimaryKey

@Entity(tableName = "exercises")
data class ExerciseEntity(
    @PrimaryKey(autoGenerate = true) val id: Long = 0,
    val name: String,
    val category: String,
    val bodyWeightOnly: Boolean,
    val description: String,
    val videoUrl: String? = null,
    val muscleGroups: List<String> = emptyList()
)

@Entity(
    tableName = "band_variants",
    foreignKeys = [
        ForeignKey(
            entity = ExerciseEntity::class,
            parentColumns = ["id"],
            childColumns = ["exerciseId"],
            onDelete = ForeignKey.CASCADE
        )
    ],
    indices = [Index("exerciseId")]
)
data class BandVariantEntity(
    @PrimaryKey(autoGenerate = true) val id: Long = 0,
    val exerciseId: Long,
    val bandColor: String,
    val rangeMinLb: Int,
    val rangeMaxLb: Int,
    val anchorType: String,
    val gripType: String,
    val difficultyScore: Int,
    val imageResId: String? = null
)

@Entity(
    tableName = "user_exercise_log",
    foreignKeys = [
        ForeignKey(
            entity = ExerciseEntity::class,
            parentColumns = ["id"],
            childColumns = ["exerciseId"],
            onDelete = ForeignKey.CASCADE
        )
    ],
    indices = [Index("exerciseId"), Index("dateEpochDay")]
)
data class UserExerciseLogEntity(
    @PrimaryKey(autoGenerate = true) val id: Long = 0,
    val dateEpochDay: Long,
    val exerciseId: Long,
    val variantId: Long? = null,
    val sets: Int,
    val reps: Int,
    val tensionPct: Int = 100,
    val notes: String? = null
)

@Entity(tableName = "programs")
data class ProgramEntity(
    @PrimaryKey(autoGenerate = true) val id: Long = 0,
    val name: String,
    val type: String,
    val exerciseIds: List<Long> = emptyList(),
    val defaultSets: Int = 3,
    val defaultReps: Int = 12
)

@Entity(tableName = "weight_log", indices = [Index("dateEpochDay")])
data class WeightLogEntity(
    @PrimaryKey(autoGenerate = true) val id: Long = 0,
    val dateEpochDay: Long,
    val weightKg: Double
)
''')

w("app/src/main/java/com/fitstart/app/data/local/Daos.kt", '''
package com.fitstart.app.data.local

import androidx.room.Dao
import androidx.room.Insert
import androidx.room.Query

@Dao
interface ExerciseDao {
    @Insert
    fun insertAll(exercises: List<ExerciseEntity>): List<Long>

    @Query("SELECT * FROM exercises")
    fun getAll(): List<ExerciseEntity>

    @Query("SELECT * FROM exercises WHERE id = :id")
    fun getById(id: Long): ExerciseEntity?

    @Query("SELECT * FROM exercises WHERE category = :category")
    fun getByCategory(category: String): List<ExerciseEntity>

    @Insert
    fun insertVariants(variants: List<BandVariantEntity>)
}

@Dao
interface WorkoutDao {
    @Insert
    fun insertLog(log: UserExerciseLogEntity)

    @Query("SELECT * FROM user_exercise_log WHERE dateEpochDay BETWEEN :from AND :to ORDER BY dateEpochDay DESC")
    fun logsBetween(from: Long, to: Long): List<UserExerciseLogEntity>

    @Insert
    fun insertProgram(program: ProgramEntity)

    @Query("SELECT * FROM programs")
    fun getPrograms(): List<ProgramEntity>
}

@Dao
interface WeightLogDao {
    @Insert
    fun insert(entry: WeightLogEntity)

    @Query("SELECT * FROM weight_log ORDER BY dateEpochDay DESC LIMIT :limit")
    fun latest(limit: Int): List<WeightLogEntity>
}
''')

w("app/src/main/java/com/fitstart/app/data/local/FitStartDatabase.kt", '''
package com.fitstart.app.data.local

import android.content.Context
import androidx.room.Database
import androidx.room.Room
import androidx.room.TypeConverters

@Database(
    entities = [
        ExerciseEntity::class,
        BandVariantEntity::class,
        UserExerciseLogEntity::class,
        ProgramEntity::class,
        WeightLogEntity::class
    ],
    version = 1,
    exportSchema = false
)
@TypeConverters(Converters::class)
abstract class FitStartDatabase : RoomDatabase() {
    abstract fun exerciseDao(): ExerciseDao
    abstract fun workoutDao(): WorkoutDao
    abstract fun weightLogDao(): WeightLogDao

    companion object {
        fun build(context: Context): FitStartDatabase =
            Room.databaseBuilder(context, FitStartDatabase::class.java, "fitstart.db")
                .build()
    }
}
''')

w("app/src/main/java/com/fitstart/app/data/profile/UserProfile.kt", '''
package com.fitstart.app.data.profile

enum class Gender { MALE, FEMALE }
enum class Goal { LOSE, MAINTAIN, GAIN }

enum class ActivityLevel(val factor: Double) {
    SEDENTARY(1.2),
    LIGHT(1.375),
    MODERATE(1.55),
    ACTIVE(1.725),
    VERY_ACTIVE(1.9)
}

data class UserProfile(
    val gender: Gender = Gender.MALE,
    val age: Int = 0,
    val heightCm: Int = 0,
    val weightKg: Double = 0.0,
    val goal: Goal = Goal.MAINTAIN,
    val activity: ActivityLevel = ActivityLevel.MODERATE,
    val targetCalories: Int? = null
)
''')

w("app/src/main/java/com/fitstart/app/data/profile/ProfileDataStore.kt", '''
package com.fitstart.app.data.profile

import android.content.Context
import androidx.datastore.preferences.core.edit
import androidx.datastore.preferences.core.intPreferencesKey
import androidx.datastore.preferences.core.stringPreferencesKey
import androidx.datastore.preferences.preferencesDataStore
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map

private val Context.profileDataStore by preferencesDataStore(name = "profile")

class ProfileDataStore(private val context: Context) {

    private object Keys {
        val gender = stringPreferencesKey("gender")
        val age = intPreferencesKey("age")
        val heightCm = intPreferencesKey("height_cm")
        val weightGrams = intPreferencesKey("weight_grams")
        val goal = stringPreferencesKey("goal")
        val activity = stringPreferencesKey("activity")
        val targetCalories = intPreferencesKey("target_calories")
        val hasProfile = stringPreferencesKey("has_profile")
    }

    val profileFlow: Flow<UserProfile?> = context.profileDataStore.data.map { prefs ->
        if (prefs[Keys.hasProfile] != "true") return@map null
        UserProfile(
            gender = prefs[Keys.gender]?.let { runCatching { Gender.valueOf(it) }.getOrNull() } ?: Gender.MALE,
            age = prefs[Keys.age] ?: 0,
            heightCm = prefs[Keys.heightCm] ?: 0,
            weightKg = (prefs[Keys.weightGrams] ?: 0) / 1000.0,
            goal = prefs[Keys.goal]?.let { runCatching { Goal.valueOf(it) }.getOrNull() } ?: Goal.MAINTAIN,
            activity = prefs[Keys.activity]?.let { runCatching { ActivityLevel.valueOf(it) }.getOrNull() }
                ?: ActivityLevel.MODERATE,
            targetCalories = if (prefs[Keys.targetCalories] != null) prefs[Keys.targetCalories] else null
        )
    }

    suspend fun save(profile: UserProfile) {
        context.profileDataStore.edit { prefs ->
            prefs[Keys.gender] = profile.gender.name
            prefs[Keys.age] = profile.age
            prefs[Keys.heightCm] = profile.heightCm
            prefs[Keys.weightGrams] = (profile.weightKg * 1000).toInt()
            prefs[Keys.goal] = profile.goal.name
            prefs[Keys.activity] = profile.activity.name
            profile.targetCalories?.let { prefs[Keys.targetCalories] = it } ?: prefs.remove(Keys.targetCalories)
            prefs[Keys.hasProfile] = "true"
        }
    }
}
''')

w("app/src/main/java/com/fitstart/app/data/profile/BandInventory.kt", '''
package com.fitstart.app.data.profile

import android.content.Context
import androidx.datastore.preferences.core.edit
import androidx.datastore.preferences.core.intPreferencesKey
import androidx.datastore.preferences.core.stringSetPreferencesKey
import androidx.datastore.preferences.preferencesDataStore
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map

private val Context.bandDataStore by preferencesDataStore(name = "bands")

data class BandInventory(val selectedColors: Set<String>, val levelScore: Int)

/** Инвентарь лент: выбранные цвета и текущий уровень нагрузки (0-100). */
class BandInventoryDataStore(private val context: Context) {

    private object Keys {
        val selected = stringSetPreferencesKey("selected")
        val level = intPreferencesKey("level_score")
    }

    val inventoryFlow: Flow<BandInventory?> = context.bandDataStore.data.map { prefs ->
        val colors = prefs[Keys.selected] ?: return@map null
        BandInventory(colors, prefs[Keys.level] ?: 30)
    }

    suspend fun save(selectedColors: Set<String>, levelScore: Int) {
        context.bandDataStore.edit { prefs ->
            prefs[Keys.selected] = selectedColors
            prefs[Keys.level] = levelScore
        }
    }
}
''')

w("app/src/main/java/com/fitstart/app/domain/FitnessCalculator.kt", '''
package com.fitstart.app.domain

import com.fitstart.app.data.profile.ActivityLevel
import com.fitstart.app.data.profile.Gender
import com.fitstart.app.data.profile.Goal
import com.fitstart.app.data.profile.UserProfile
import kotlin.math.max
import kotlin.math.roundToInt

data class Macros(val proteinG: Int, val fatG: Int, val carbG: Int)

/**
 * Расчёты из спецификации (раздел 4):
 * BMR по Миффлину-Сан Жеору, TDEE по активности, целевые калории и макросы.
 */
object FitnessCalculator {

    fun bmr(profile: UserProfile): Int {
        val base = 10.0 * profile.weightKg + 6.25 * profile.heightCm - 5.0 * profile.age
        return (base + if (profile.gender == Gender.MALE) 5.0 else -161.0).roundToInt()
    }

    fun tdee(profile: UserProfile): Int =
        (bmr(profile) * profile.activity.factor).roundToInt()

    fun targetCalories(profile: UserProfile): Int {
        profile.targetCalories?.let { return it }
        val tdee = tdee(profile)
        return when (profile.goal) {
            Goal.LOSE -> max(1200, (tdee * 0.9).roundToInt())
            Goal.MAINTAIN -> tdee
            Goal.GAIN -> (tdee * 1.075).roundToInt()
        }
    }

    fun macros(profile: UserProfile, proteinPerKg: Double? = null, fatPerKg: Double? = null): Macros {
        val proteinPerKgValue = proteinPerKg ?: if (profile.goal == Goal.GAIN) 2.2 else 1.6
        val proteinG = max(1.6, proteinPerKgValue) * profile.weightKg
        val fatG = max(0.8, fatPerKg ?: 0.9) * profile.weightKg
        val target = targetCalories(profile)
        val carbG = (target - proteinG * 4 - fatG * 9) / 4.0
        return Macros(
            proteinG = proteinG.roundToInt(),
            fatG = fatG.roundToInt(),
            carbG = max(0, carbG.roundToInt())
        )
    }
}
''')

w("README.md", '''
# Fit-start (FitStart)

Приложение для новичка: тренировки с собственным весом и резинками, питание, знания.

## Сборка
Проект собирается автоматически в GitHub Actions (см. workflow в корне репозитория).
Локально: откройте папку FitStart в Android Studio и нажмите Run.

## Структура
- `app/src/main/java/com/fitstart/app/ui/` — экраны, тема, навигация (Compose)
- `app/src/main/java/com/fitstart/app/data/local/` — база Room
- `app/src/main/java/com/fitstart/app/data/profile/` — профиль и инвентарь лент в DataStore
- `app/src/main/java/com/fitstart/app/domain/` — расчёты BMR/TDEE/макросов
''')

# ---------------- Gradle wrapper ----------------

WRAPPER_BASE = "https://raw.githubusercontent.com/gradle/gradle/v8.9.0/gradle/wrapper/"

def download(url, dest):
    req = urllib.request.Request(url, headers={"User-Agent": "fitstart-generator"})
    with urllib.request.urlopen(req, timeout=60) as resp, open(dest, "wb") as fh:
        fh.write(resp.read())

try:
    os.makedirs(os.path.join(ROOT, "gradle", "wrapper"), exist_ok=True)
    download(WRAPPER_BASE + "gradle-wrapper.jar", os.path.join(ROOT, "gradle", "wrapper", "gradle-wrapper.jar"))
    w("gradle/wrapper/gradle-wrapper.properties", '''
distributionBase=GRADLE_USER_HOME
distributionPath=wrapper/dists
distributionUrl=https\\://services.gradle.org/distributions/gradle-8.9-bin.zip
networkTimeout=10000
validateDistributionUrl=true
zipStoreBase=GRADLE_USER_HOME
zipStorePath=wrapper/dists
''')
    download("https://raw.githubusercontent.com/gradle/gradle/v8.9.0/gradlew", os.path.join(ROOT, "gradlew"))
    download("https://raw.githubusercontent.com/gradle/gradle/v8.9.0/gradlew.bat", os.path.join(ROOT, "gradlew.bat"))
    gradlew_path = os.path.join(ROOT, "gradlew")
    mode = os.stat(gradlew_path).st_mode
    os.chmod(gradlew_path, mode | stat.S_IEXEC | stat.S_IXGRP | stat.S_IXOTH)
    print("Gradle wrapper скачан.")
except Exception as exc:
    print("Не удалось скачать Gradle wrapper:", exc)

props_path = os.path.join(ROOT, "gradle", "wrapper", "gradle-wrapper.properties")
with open(props_path, encoding="utf-8") as fh:
    lines = fh.read().splitlines()
fixed = [l.replace(chr(92), "") if l.startswith("distributionUrl") else l for l in lines]
with open(props_path, "w", encoding="utf-8") as fh:
    fh.write("\n".join(fixed) + "\n")

file_count = sum(len(files) for _, _, files in os.walk(ROOT))
print("Готово. Создано файлов:", file_count)
print("Дальше: сборка идёт в GitHub Actions; локально — откройте папку FitStart в Android Studio.")