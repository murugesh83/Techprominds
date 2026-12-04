<?php
/**
 * Plugin Name:       Techpro Intake Assistant
 * Description:       24/7 website intake assistant for law firms: answers visitors instantly, collects intake details, flags urgent matters, books consultations and emails each lead to the firm. Never gives legal advice.
 * Version:           0.1.0
 * Requires at least: 6.0
 * Requires PHP:      7.4
 * Author:            Techpro Minds
 * License:           GPL-2.0-or-later
 * Text Domain:       techpro-intake
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

define( 'TPI_VERSION', '0.1.0' );
define( 'TPI_OPTION', 'tpi_settings' );

/** Default settings. The API key is stored server-side only and never sent to the browser. */
function tpi_defaults() {
	return array(
		'enabled'        => '1',
		'firm_name'      => get_bloginfo( 'name' ),
		'phone'          => '',
		'notify_email'   => get_option( 'admin_email' ),
		'booking_url'    => '',
		'office_hours'   => 'Monday–Friday, 9 AM–6 PM',
		'practice_areas' => "Family immigration\nWork visa\nGreen card\nCitizenship\nSomething else",
		'accent'         => '#1f4e8c',
		'ai_enabled'     => '0',
		'api_key'        => '',
		'model'          => 'claude-haiku-5-5',
		'firm_facts'     => '',
	);
}

function tpi_settings() {
	return wp_parse_args( (array) get_option( TPI_OPTION, array() ), tpi_defaults() );
}

/* ---------------------------------------------------------------------------
 * Leads are stored as a private post type so the firm can review them in wp-admin.
 * ------------------------------------------------------------------------ */
add_action( 'init', function () {
	register_post_type(
		'tpi_lead',
		array(
			'labels'          => array( 'name' => 'Intake leads', 'singular_name' => 'Intake lead' ),
			'public'          => false,
			'show_ui'         => true,
			'show_in_menu'    => true,
			'menu_icon'       => 'dashicons-format-chat',
			'supports'        => array( 'title', 'editor' ),
			'capability_type' => 'post',
			'capabilities'    => array( 'create_posts' => 'do_not_allow' ),
			'map_meta_cap'    => true,
		)
	);
} );

/* ---------------------------------------------------------------------------
 * Front end: load the widget and pass non-secret settings.
 * ------------------------------------------------------------------------ */
add_action( 'wp_enqueue_scripts', function () {
	$s = tpi_settings();
	if ( '1' !== $s['enabled'] ) {
		return;
	}
	$base = plugin_dir_url( __FILE__ ) . 'assets/';
	wp_enqueue_style( 'tpi-intake', $base . 'intake.css', array(), TPI_VERSION );
	wp_enqueue_script( 'tpi-intake', $base . 'intake.js', array(), TPI_VERSION, true );

	$areas = array_values( array_filter( array_map( 'trim', explode( "\n", (string) $s['practice_areas'] ) ) ) );
	wp_add_inline_script(
		'tpi-intake',
		'window.TPIntakeConfig = ' . wp_json_encode(
			array(
				'mode'          => 'live',
				'firmName'      => $s['firm_name'],
				'phone'         => $s['phone'],
				'bookingUrl'    => esc_url_raw( $s['booking_url'] ),
				'officeHours'   => $s['office_hours'],
				'practiceAreas' => $areas,
				'accent'        => sanitize_hex_color( $s['accent'] ) ? $s['accent'] : '#1f4e8c',
				'aiEnabled'     => ( '1' === $s['ai_enabled'] && '' !== $s['api_key'] ),
				'restUrl'       => esc_url_raw( rest_url( 'techpro-intake/v1/' ) ),
				'nonce'         => wp_create_nonce( 'wp_rest' ),
			)
		) . ';',
		'before'
	);
} );

/* ---------------------------------------------------------------------------
 * REST endpoints: /lead (save + email) and /ask (AI answers, optional).
 * ------------------------------------------------------------------------ */
add_action( 'rest_api_init', function () {
	register_rest_route( 'techpro-intake/v1', '/lead', array(
		'methods'             => 'POST',
		'callback'            => 'tpi_rest_lead',
		'permission_callback' => 'tpi_check_request',
	) );
	register_rest_route( 'techpro-intake/v1', '/ask', array(
		'methods'             => 'POST',
		'callback'            => 'tpi_rest_ask',
		'permission_callback' => 'tpi_check_request',
	) );
} );

/** Requests must carry the wp_rest nonce printed on the page, and are rate limited per IP. */
function tpi_check_request( WP_REST_Request $req ) {
	if ( ! wp_verify_nonce( $req->get_header( 'x_wp_nonce' ), 'wp_rest' ) ) {
		return new WP_Error( 'tpi_forbidden', 'Invalid request.', array( 'status' => 403 ) );
	}
	$ip  = isset( $_SERVER['REMOTE_ADDR'] ) ? sanitize_text_field( wp_unslash( $_SERVER['REMOTE_ADDR'] ) ) : 'unknown';
	$key = 'tpi_rl_' . md5( $ip . '|' . $req->get_route() );
	$hits = (int) get_transient( $key );
	$limit = ( false !== strpos( $req->get_route(), '/lead' ) ) ? 5 : 30;
	if ( $hits >= $limit ) {
		return new WP_Error( 'tpi_rate_limited', 'Too many requests. Please call the office.', array( 'status' => 429 ) );
	}
	set_transient( $key, $hits + 1, HOUR_IN_SECONDS );
	return true;
}

function tpi_clean( $value, $max = 500 ) {
	return mb_substr( sanitize_textarea_field( (string) $value ), 0, $max );
}

function tpi_rest_lead( WP_REST_Request $req ) {
	$p    = (array) $req->get_json_params();
	$lead = array(
		'Matter'       => tpi_clean( $p['area'] ?? '', 120 ),
		'Urgency'      => tpi_clean( $p['urgency'] ?? '', 120 ),
		'Details'      => tpi_clean( $p['details'] ?? '', 1000 ),
		'Location'     => tpi_clean( $p['location'] ?? '', 120 ),
		'Name'         => tpi_clean( $p['name'] ?? '', 120 ),
		'Email'        => sanitize_email( $p['email'] ?? '' ),
		'Phone'        => tpi_clean( $p['phone'] ?? '', 40 ),
		'Texts OK'     => ! empty( $p['textConsent'] ) ? 'Yes' : 'No',
		'Consultation' => tpi_clean( $p['slot'] ?? '', 120 ),
	);
	if ( '' === $lead['Name'] || ! is_email( $lead['Email'] ) ) {
		return new WP_Error( 'tpi_invalid', 'Name and a valid email are required.', array( 'status' => 400 ) );
	}
	$transcript = array_slice( array_map( function ( $line ) { return tpi_clean( $line, 600 ); }, (array) ( $p['transcript'] ?? array() ) ), 0, 60 );

	$body = '';
	foreach ( $lead as $k => $v ) {
		$body .= $k . ': ' . ( '' === $v ? '—' : $v ) . "\n";
	}
	$body .= "\n--- Chat transcript ---\n" . implode( "\n", $transcript );

	$urgent = ( 0 === stripos( $lead['Urgency'], 'URGENT' ) );
	$title  = ( $urgent ? '[URGENT] ' : '' ) . $lead['Name'] . ' — ' . $lead['Matter'];

	wp_insert_post( array(
		'post_type'    => 'tpi_lead',
		'post_status'  => 'private',
		'post_title'   => $title,
		'post_content' => $body,
	) );

	$s = tpi_settings();
	if ( is_email( $s['notify_email'] ) ) {
		wp_mail(
			$s['notify_email'],
			'New website inquiry: ' . $title,
			$body . "\n\nThis inquiry came from the website intake assistant. It has not been reviewed by an attorney.",
			array( 'Reply-To: ' . $lead['Name'] . ' <' . $lead['Email'] . '>' )
		);
	}
	return rest_ensure_response( array( 'ok' => true ) );
}

/** Optional AI answers for general questions, with strict guardrails. */
function tpi_rest_ask( WP_REST_Request $req ) {
	$s = tpi_settings();
	$fallback = 'That’s a good question for the attorney, and I can’t give legal advice. The fastest way to get an answer is a consultation.';
	if ( '1' !== $s['ai_enabled'] || '' === $s['api_key'] ) {
		return rest_ensure_response( array( 'answer' => $fallback ) );
	}
	$question = tpi_clean( $req->get_param( 'question' ), 600 );
	if ( '' === $question ) {
		return rest_ensure_response( array( 'answer' => $fallback ) );
	}

	$system = sprintf(
		"You are the virtual intake assistant on the website of %s, a law firm. Office hours: %s. Phone: %s.\n" .
		"Firm facts you may use (do not invent anything else): %s\n\n" .
		"Rules:\n" .
		"- You are not a lawyer. Never give legal advice, never predict outcomes, never say what someone qualifies for, never quote fees unless they appear in the firm facts.\n" .
		"- Answer only general questions about the firm (services, hours, location, languages, how consultations work). For anything about a person's specific case, say an attorney must review it and suggest booking a consultation.\n" .
		"- If someone mentions detention, arrest, a court date in the next few days, or any emergency, tell them to call the office immediately.\n" .
		"- Never ask for passport numbers, A-numbers, Social Security numbers or other ID numbers.\n" .
		"- Be warm, brief (under 70 words) and reply in the visitor's language.",
		$s['firm_name'],
		$s['office_hours'],
		$s['phone'] ? $s['phone'] : 'see website',
		$s['firm_facts'] ? $s['firm_facts'] : 'none provided'
	);

	$response = wp_remote_post( 'https://api.anthropic.com/v1/messages', array(
		'timeout' => 20,
		'headers' => array(
			'x-api-key'         => $s['api_key'],
			'anthropic-version' => '2023-06-01',
			'content-type'      => 'application/json',
		),
		'body'    => wp_json_encode( array(
			'model'      => $s['model'],
			'max_tokens' => 300,
			'system'     => $system,
			'messages'   => array( array( 'role' => 'user', 'content' => $question ) ),
		) ),
	) );

	if ( is_wp_error( $response ) || 200 !== wp_remote_retrieve_response_code( $response ) ) {
		return rest_ensure_response( array( 'answer' => $fallback ) );
	}
	$data   = json_decode( wp_remote_retrieve_body( $response ), true );
	$answer = '';
	foreach ( (array) ( $data['content'] ?? array() ) as $block ) {
		if ( 'text' === ( $block['type'] ?? '' ) ) {
			$answer .= $block['text'];
		}
	}
	$answer = tpi_clean( $answer, 1200 );
	return rest_ensure_response( array( 'answer' => '' !== $answer ? $answer : $fallback ) );
}

/* ---------------------------------------------------------------------------
 * Settings page: Settings → Intake Assistant.
 * ------------------------------------------------------------------------ */
add_action( 'admin_menu', function () {
	add_options_page( 'Intake Assistant', 'Intake Assistant', 'manage_options', 'tpi-intake', 'tpi_settings_page' );
} );

add_action( 'admin_init', function () {
	register_setting( 'tpi_group', TPI_OPTION, array( 'sanitize_callback' => 'tpi_sanitize_settings' ) );
} );

function tpi_sanitize_settings( $in ) {
	$in  = (array) $in;
	$old = tpi_settings();
	$out = array(
		'enabled'        => empty( $in['enabled'] ) ? '0' : '1',
		'firm_name'      => sanitize_text_field( $in['firm_name'] ?? '' ),
		'phone'          => sanitize_text_field( $in['phone'] ?? '' ),
		'notify_email'   => sanitize_email( $in['notify_email'] ?? '' ),
		'booking_url'    => esc_url_raw( $in['booking_url'] ?? '' ),
		'office_hours'   => sanitize_text_field( $in['office_hours'] ?? '' ),
		'practice_areas' => sanitize_textarea_field( $in['practice_areas'] ?? '' ),
		'accent'         => sanitize_hex_color( $in['accent'] ?? '' ) ? $in['accent'] : '#1f4e8c',
		'ai_enabled'     => empty( $in['ai_enabled'] ) ? '0' : '1',
		'model'          => sanitize_text_field( $in['model'] ?? 'claude-haiku-5-5' ),
		'firm_facts'     => sanitize_textarea_field( $in['firm_facts'] ?? '' ),
	);
	// Keep the stored key unless a new one is typed in.
	$new_key        = trim( (string) ( $in['api_key'] ?? '' ) );
	$out['api_key'] = '' !== $new_key ? sanitize_text_field( $new_key ) : $old['api_key'];
	return $out;
}

function tpi_settings_page() {
	if ( ! current_user_can( 'manage_options' ) ) {
		return;
	}
	$s = tpi_settings();
	$f = function ( $key ) {
		return esc_attr( TPI_OPTION . '[' . $key . ']' );
	};
	?>
	<div class="wrap">
		<h1>Intake Assistant</h1>
		<p>The assistant collects intake details, flags urgent matters and books consultations. It always tells visitors it is not a lawyer and does not give legal advice. New inquiries appear under <strong>Intake leads</strong> and are emailed to the address below.</p>
		<form method="post" action="options.php">
			<?php settings_fields( 'tpi_group' ); ?>
			<table class="form-table" role="presentation">
				<tr><th scope="row">Show on website</th><td><label><input type="checkbox" name="<?php echo $f( 'enabled' ); ?>" value="1" <?php checked( '1', $s['enabled'] ); ?>> Enabled</label></td></tr>
				<tr><th scope="row"><label for="tpi-firm">Firm name</label></th><td><input id="tpi-firm" class="regular-text" name="<?php echo $f( 'firm_name' ); ?>" value="<?php echo esc_attr( $s['firm_name'] ); ?>"></td></tr>
				<tr><th scope="row"><label for="tpi-phone">Office phone</label></th><td><input id="tpi-phone" class="regular-text" name="<?php echo $f( 'phone' ); ?>" value="<?php echo esc_attr( $s['phone'] ); ?>"></td></tr>
				<tr><th scope="row"><label for="tpi-email">Send new inquiries to</label></th><td><input id="tpi-email" type="email" class="regular-text" name="<?php echo $f( 'notify_email' ); ?>" value="<?php echo esc_attr( $s['notify_email'] ); ?>"></td></tr>
				<tr><th scope="row"><label for="tpi-book">Booking link</label></th><td><input id="tpi-book" type="url" class="regular-text" name="<?php echo $f( 'booking_url' ); ?>" value="<?php echo esc_attr( $s['booking_url'] ); ?>" placeholder="https://cal.com/your-firm/consultation"><p class="description">Calendly, Cal.com, Clio or any scheduling page.</p></td></tr>
				<tr><th scope="row"><label for="tpi-hours">Office hours</label></th><td><input id="tpi-hours" class="regular-text" name="<?php echo $f( 'office_hours' ); ?>" value="<?php echo esc_attr( $s['office_hours'] ); ?>"></td></tr>
				<tr><th scope="row"><label for="tpi-areas">Practice areas</label></th><td><textarea id="tpi-areas" rows="5" class="large-text" name="<?php echo $f( 'practice_areas' ); ?>"><?php echo esc_textarea( $s['practice_areas'] ); ?></textarea><p class="description">One per line. Shown as buttons.</p></td></tr>
				<tr><th scope="row"><label for="tpi-accent">Brand color</label></th><td><input id="tpi-accent" name="<?php echo $f( 'accent' ); ?>" value="<?php echo esc_attr( $s['accent'] ); ?>"></td></tr>
				<tr><th scope="row">AI answers</th><td><label><input type="checkbox" name="<?php echo $f( 'ai_enabled' ); ?>" value="1" <?php checked( '1', $s['ai_enabled'] ); ?>> Answer general questions with AI</label><p class="description">Without this, the assistant still runs the intake and points questions to a consultation.</p></td></tr>
				<tr><th scope="row"><label for="tpi-key">Anthropic API key</label></th><td><input id="tpi-key" type="password" class="regular-text" autocomplete="off" name="<?php echo $f( 'api_key' ); ?>" value="" placeholder="<?php echo $s['api_key'] ? 'Saved — leave blank to keep' : 'sk-ant-…'; ?>"><p class="description">Stored on this server only; never sent to visitors' browsers.</p></td></tr>
				<tr><th scope="row"><label for="tpi-model">Model</label></th><td><input id="tpi-model" class="regular-text" name="<?php echo $f( 'model' ); ?>" value="<?php echo esc_attr( $s['model'] ); ?>"></td></tr>
				<tr><th scope="row"><label for="tpi-facts">Firm facts for AI</label></th><td><textarea id="tpi-facts" rows="5" class="large-text" name="<?php echo $f( 'firm_facts' ); ?>"><?php echo esc_textarea( $s['firm_facts'] ); ?></textarea><p class="description">Address, languages, consultation fee, services. The AI uses only these facts.</p></td></tr>
			</table>
			<?php submit_button(); ?>
		</form>
	</div>
	<?php
}
