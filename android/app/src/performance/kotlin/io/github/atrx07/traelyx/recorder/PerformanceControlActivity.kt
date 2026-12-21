package io.github.atrx07.traelyx.recorder

import android.app.Activity
import android.content.Intent
import android.os.Bundle
import android.os.Build
import android.os.Handler
import android.os.Looper
import android.widget.Button
import android.widget.LinearLayout
import android.widget.TextView
import java.io.File
import org.json.JSONObject

/** Shell/DUMP-protected entrypoint present only in the isolated profile QA APK. */
class PerformanceControlActivity : Activity() {
    private lateinit var status: TextView
    private var recordingSeconds = PerformanceControlService.DEFAULT_RECORDING_SECONDS
    private val idleOnly get() = intent.action == PerformanceControlService.START_IDLE ||
        intent.getBooleanExtra(PerformanceControlService.VIEW_IDLE_EXTRA, false)
    private val progressName get() = if (idleOnly) PerformanceControlService.IDLE_PROGRESS_NAME
        else PerformanceControlService.RECORDER_PROGRESS_NAME
    private val handler = Handler(Looper.getMainLooper())
    private val refresh = object : Runnable {
        override fun run() {
            renderStatus()
            handler.postDelayed(this, 500)
        }
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        check(packageName == "io.github.atrx07.traelyx.hardening")
        status = TextView(this).apply { textSize = 20f; setPadding(30, 45, 30, 30) }
        setContentView(LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            addView(status)
            addView(Button(this@PerformanceControlActivity).apply {
                text = "Cancel this QA test"
                setOnClickListener { startService(Intent(this@PerformanceControlActivity,
                    PerformanceControlService::class.java).setAction(PerformanceControlService.CANCEL)) }
            })
        })
        val action = intent.action
        if ((action == PerformanceControlService.START || action == PerformanceControlService.START_IDLE) &&
            savedInstanceState == null && !File(noBackupFilesDir, PerformanceControlService.JOURNAL_NAME).exists() &&
            (!idleOnly || !File(noBackupFilesDir, progressName).exists())) {
            val key = PerformanceControlService.RECORDING_SECONDS_EXTRA
            val pairedRun = intent.getStringExtra(PerformanceControlService.PAIRED_RUN_EXTRA)
            if (!idleOnly) {
                recordingSeconds = intent.getIntExtra(key, PerformanceControlService.DEFAULT_RECORDING_SECONDS)
                check(recordingSeconds == PerformanceControlService.DEFAULT_RECORDING_SECONDS ||
                    recordingSeconds == PerformanceControlService.SUSTAINED_RECORDING_SECONDS ||
                    (pairedRun != null && recordingSeconds == PerformanceControlService.PAIRED_REHEARSAL_SECONDS))
            }
            val start = Intent(this, PerformanceControlService::class.java).setAction(action)
            if (!idleOnly) start.putExtra(key, recordingSeconds)
            pairedRun?.let {
                start.putExtra(PerformanceControlService.PAIRED_RUN_EXTRA, it)
            }
            if (Build.VERSION.SDK_INT >= 26) startForegroundService(start) else startService(start)
            status.text = if (idleOnly) "Preparing idle diagnostic. Keep USB connected until Codex confirms readiness."
                else "Preparing isolated QA recorder. Keep USB connected until Codex confirms readiness."
        } else if (intent.action == PerformanceControlService.CANCEL) {
            startService(Intent(this, PerformanceControlService::class.java).setAction(PerformanceControlService.CANCEL))
        }
    }

    override fun onResume() {
        super.onResume()
        refresh.run()
    }

    override fun onPause() {
        handler.removeCallbacks(refresh)
        super.onPause()
    }

    private fun renderStatus() {
        val stage = runCatching { JSONObject(File(noBackupFilesDir, progressName).readText())
            .getString("stage") }.getOrDefault("preparing")
        val message = when (stage) {
            "ready_to_unplug_and_lock" -> {
                val minutes = if (idleOnly) 4 else recordingSeconds / 60 + 5
                "Ready. When Codex confirms: unplug USB, press Power once to lock, then leave the phone unused for about $minutes minutes. A QA notification remains."
            }
            "complete" -> "QA finished. Reconnect USB for result verification."
            "passive_idle_handoff" -> "Recording finalized. Leave the phone unplugged and locked until the full test time has passed."
            "failed" -> "QA stopped without a valid pass. Reconnect USB for inspection."
            else -> "Isolated QA status: $stage. Keep the phone unused while measuring."
        }
        if (status.text.toString() != message) status.text = message
    }
}
