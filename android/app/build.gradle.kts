// Preguntas Biblicas - Android app (WebView that opens the single screen ui/ of this repository).
// The ui/ folder (repository root) is copied to the assets on every build (task copiarUi); do not duplicate it by hand.
plugins {
    alias(libs.plugins.android.application)
    alias(libs.plugins.kotlin.android)
}

val pastaUi = rootProject.file("../ui")
val assetsGerados = layout.buildDirectory.dir("quizAssets")

val copiarUi = tasks.register<Sync>("copiarUi") {
    from(pastaUi)
    into(assetsGerados.map { it.dir("ui") })
}

android {
    namespace = "br.app.biblialivre.preguntasbiblicas"
    compileSdk = 34

    defaultConfig {
        // Own ID: installs next to Bible Quiz, Quiz Biblico, the ARC-1911 Bible and Biblia Traduzida.
        applicationId = "br.app.biblialivre.preguntasbiblicas"
        minSdk = 24
        targetSdk = 34
        versionCode = 2
        versionName = "1.1"
    }

    buildTypes {
        release {
            isMinifyEnabled = false
        }
    }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_11
        targetCompatibility = JavaVersion.VERSION_11
    }
    kotlinOptions {
        jvmTarget = "11"
    }
    sourceSets {
        getByName("main") {
            assets.srcDir(assetsGerados)
        }
    }
}

tasks.named("preBuild") { dependsOn(copiarUi) }
tasks.matching { it.name.endsWith("Assets") || it.name.startsWith("lint") }.configureEach {
    if (name != "copiarUi") dependsOn(copiarUi)
}
