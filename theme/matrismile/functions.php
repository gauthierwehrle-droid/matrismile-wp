<?php
/**
 * Thème Matrismile : version de présentation des 6 propositions de page d'accueil.
 *
 * La proposition affichée est réglée par l'option « matrismile_proposition » (1 à 7),
 * écrite par le blueprint WordPress Playground. En-tête, pied de page, feuille de
 * style et logo suivent la proposition choisie.
 *
 * @package Matrismile
 */

defined( 'ABSPATH' ) || exit;

/** Numéro de la proposition active (1 à 7). */
function matrismile_proposition() {
	$n = (int) get_option( 'matrismile_proposition', 1 );
	return ( $n >= 1 && $n <= 7 ) ? $n : 1;
}

/** Proposition dont la variante reprend la mise en page (7 = 2 en bleu glacier). */
function matrismile_base() {
	$n = matrismile_proposition();
	return 7 === $n ? 2 : $n;
}

/** Feuilles de style de la proposition active (la base, puis la variante). */
function matrismile_feuilles() {
	$n = matrismile_proposition();
	$b = matrismile_base();
	return $b === $n ? array( "assets/css/p{$n}.css" ) : array( "assets/css/p{$b}.css", "assets/css/p{$n}.css" );
}

add_action( 'after_setup_theme', function () {
	add_theme_support( 'editor-styles' );
	add_theme_support( 'responsive-embeds' );
	add_editor_style( array_merge( array( 'assets/css/polices.css', 'assets/css/base.css' ), matrismile_feuilles() ) );
} );

add_action( 'wp_enqueue_scripts', function () {
	$v = wp_get_theme()->get( 'Version' );
	$n = matrismile_proposition();
	wp_enqueue_style( 'matrismile-polices', get_theme_file_uri( 'assets/css/polices.css' ), array(), $v );
	wp_enqueue_style( 'matrismile-base', get_theme_file_uri( 'assets/css/base.css' ), array( 'matrismile-polices' ), $v );
	$dep = 'matrismile-base';
	foreach ( matrismile_feuilles() as $i => $feuille ) {
		wp_enqueue_style( "matrismile-proposition-{$i}", get_theme_file_uri( $feuille ), array( $dep ), $v );
		$dep = "matrismile-proposition-{$i}";
	}
	wp_enqueue_script( 'matrismile', get_theme_file_uri( 'assets/js/base.js' ), array(), $v, array( 'strategy' => 'defer', 'in_footer' => true ) );
} );

/* Classes « mx pN » sur <body> (et dans l'éditeur) pour activer la charte de la proposition. */
add_filter( 'body_class', function ( $c ) {
	$c[] = 'mx';
	$c[] = 'p' . matrismile_base();
	$c[] = 'p' . matrismile_proposition();
	return $c;
} );
add_filter( 'admin_body_class', function ( $c ) {
	return $c . ' mx p' . matrismile_base() . ' p' . matrismile_proposition();
} );

/* En-tête et pied de page de la proposition active. */
add_filter( 'render_block_data', function ( $block ) {
	if ( 'core/template-part' === ( $block['blockName'] ?? '' ) ) {
		$slug = $block['attrs']['slug'] ?? '';
		if ( in_array( $slug, array( 'header', 'footer' ), true ) ) {
			$block['attrs']['slug'] = $slug . '-' . matrismile_proposition();
		}
	}
	return $block;
} );

/* Icône du site (favicon) assortie au logo. */
add_action( 'wp_head', function () {
	printf( '<link rel="icon" href="%s" type="image/svg+xml">' . "\n", esc_url( get_theme_file_uri( 'assets/logos/icone-' . matrismile_proposition() . '.svg' ) ) );
	echo '<meta name="robots" content="noindex, nofollow">' . "\n";
}, 2 );

/*
 * Liens relatifs à la racine (« /equipe/ ») : quand WordPress tourne dans un
 * sous-dossier (WordPress Playground, préproduction), on les préfixe par le
 * chemin du site. Sans effet une fois le site installé à la racine du domaine.
 */
function matrismile_prefixer_liens( $html ) {
	$chemin = trim( (string) wp_parse_url( home_url(), PHP_URL_PATH ), '/' );
	if ( '' === $chemin || false === strpos( $html, 'href="/' ) ) {
		return $html;
	}
	return preg_replace( '#href="/(?!/)(?!' . preg_quote( $chemin, '#' ) . '/)#', 'href="/' . $chemin . '/', $html );
}
add_filter( 'render_block', function ( $html, $block ) {
	if ( ! empty( $block['innerBlocks'] ) ) {
		return $html;
	}
	return matrismile_prefixer_liens( $html );
}, 20, 2 );
