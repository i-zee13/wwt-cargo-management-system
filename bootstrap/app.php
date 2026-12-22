<?php

use App\Http\Middleware\Authenticate;
use App\Http\Middleware\CustomMiddleware;
use App\Http\Middleware\CustomMiddlewareForRoutes;
use App\Http\Middleware\ForceHttps;
use App\Http\Middleware\LangSet;
use App\Http\Middleware\RedirectIfAuthenticated;
use App\Http\Middleware\RedirectIfNotAuthenticatedClients;
use Illuminate\Foundation\Application;
use Illuminate\Foundation\Configuration\Exceptions;
use Illuminate\Foundation\Configuration\Middleware;
use Illuminate\Http\Request;

return Application::configure(basePath: dirname(__DIR__))
    ->withRouting(
        web: __DIR__.'/../routes/web.php',
        api: __DIR__.'/../routes/api.php',
        commands: __DIR__.'/../routes/console.php',
        health: '/up',
        then: function () {
            require base_path('routes/mcp.php');
        },
    )
    ->withMiddleware(function (Middleware $middleware) {
        $middleware->trustProxies(at: '*');

        $middleware->web(prepend: [
            ForceHttps::class,
        ]);

        $middleware->alias([
            'auth' => Authenticate::class,
            'auth.clients' => RedirectIfNotAuthenticatedClients::class,
            'guest' => RedirectIfAuthenticated::class,
            'is_password_changed' => CustomMiddleware::class,
            'is_route_assigned' => CustomMiddlewareForRoutes::class,
            'lang_set' => LangSet::class,
        ]);

        // Laravel 11 defaults to route('login'), which this app does not define.
        $middleware->redirectGuestsTo(fn (Request $request) => loginRedirectUrl($request));
    })
    ->withExceptions(function (Exceptions $exceptions) {
        $redirectExpiredPage = function (Request $request) {
            if ($request->expectsJson()) {
                return response()->json(['message' => 'Page expired. Please refresh and try again.'], 419);
            }

            if (\Illuminate\Support\Facades\Auth::guard('web')->check()) {
                return redirect('/admin/home');
            }

            if (\Illuminate\Support\Facades\Auth::guard('clients')->check()) {
                return redirect('/customer-home');
            }

            return redirect()
                ->to(loginRedirectUrl($request))
                ->with('error', 'Your session expired. Please sign in again.');
        };

        $exceptions->render(function (\Illuminate\Session\TokenMismatchException $e, Request $request) use ($redirectExpiredPage) {
            return $redirectExpiredPage($request);
        });

        // Laravel converts TokenMismatchException into HttpException 419 before rendering.
        $exceptions->render(function (\Symfony\Component\HttpKernel\Exception\HttpException $e, Request $request) use ($redirectExpiredPage) {
            if ($e->getStatusCode() !== 419) {
                return null;
            }

            return $redirectExpiredPage($request);
        });
    })
    ->create();
