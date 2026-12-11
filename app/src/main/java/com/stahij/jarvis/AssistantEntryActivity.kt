package com.stahij.jarvis

import android.app.Activity
import android.content.Intent
import android.os.Bundle

/** User-facing app-drawer entry point; does not require the companion app permission. */
class AssistantEntryActivity : Activity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        startActivity(Intent(this, ChatHubActivity::class.java))
        finish()
    }
}
