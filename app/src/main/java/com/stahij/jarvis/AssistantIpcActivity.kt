package com.stahij.jarvis

import android.app.Activity
import android.content.Intent
import android.os.Bundle

/** Signature-permission protected entry point used only by the companion Launcher. */
class AssistantIpcActivity : Activity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        startActivity(Intent(this, ChatHubActivity::class.java))
        finish()
    }
}
